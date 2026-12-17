#!/usr/bin/env python3
"""Send-only PAPER reporting helper invoked by the central Bale control-center workflow."""
from __future__ import annotations
import argparse, csv, hashlib, json, os, sys, urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

# Direct script execution sets sys.path[0] to scripts/, not the repository root.
# Add the root before importing the shared project-control package.
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.project_control import read_required_project_documents

DEFAULT_STATE = ROOT / "reports" / "trade_reporting_agent" / "state.json"
MAX_IDS = 50000

def now_utc():
    return datetime.now(timezone.utc)

def parse_ms(value):
    if not value:
        return None
    if isinstance(value, (int, float)):
        return int(value)
    value = str(value).strip()
    if value.isdigit():
        n = int(value)
        return n if n > 10**12 else n * 1000
    return int(datetime.fromisoformat(value.replace("Z", "+00:00")).timestamp() * 1000)

def fmt_time(value):
    stamp = parse_ms(value)
    return datetime.fromtimestamp(stamp / 1000, timezone.utc).strftime("%Y-%m-%d %H:%M UTC") if stamp else "نامشخص"

def load_state(path):
    if path.exists():
        state = json.loads(path.read_text(encoding="utf-8"))
        if state.get("schema_version") != 1:
            raise ValueError("Unsupported reporting state schema.")
        return state
    return {"schema_version": 1, "initialized": False, "processed_trade_ids": [],
            "market_watermarks_ms": {}, "daily_trade_events": [], "latest_summary": {},
            "reported_run_ids": [], "last_daily_report_date": None}

def save_state(path, state):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(path)

def make_trade_id(exchange, symbol, row):
    keys = ("strategy", "regime", "side", "entry_t", "exit_t", "entry_price", "exit_price")
    raw = "|".join(str(row.get(k, "")) for k in keys)
    return hashlib.sha256((exchange + "|" + symbol + "|" + raw).encode()).hexdigest()

def read_artifact(artifact_dir):
    root = Path(artifact_dir)
    latest_path = root / "latest_summary.json"
    if not latest_path.exists():
        found = list(root.glob("**/latest_summary.json"))
        if found:
            latest_path = found[0]
    if not latest_path.exists():
        raise FileNotFoundError("latest_summary.json missing from research artifact.")
    latest = json.loads(latest_path.read_text(encoding="utf-8"))
    trades, watermarks = [], {}
    for summary_path in root.glob("**/summary.json"):
        summary = json.loads(summary_path.read_text(encoding="utf-8"))
        exchange, symbol = str(summary.get("exchange", "unknown")), str(summary.get("symbol", "unknown"))
        regime_state = {}
        for regime, details in summary.get("selections", {}).items():
            regime_state[regime] = {
                "status": details.get("status", "unknown"),
                "strategies": details.get("strategies") or (
                    [details.get("strategy")] if details.get("strategy") else []
                ),
                "params": details.get("params"),
            }
        latest.setdefault("market_regime_status", []).append({
            "exchange": exchange, "symbol": symbol, "regimes": regime_state,
        })
        key = exchange + "|" + symbol
        last_candle = parse_ms(summary.get("last_candle_utc"))
        if last_candle:
            watermarks[key] = max(last_candle, watermarks.get(key, 0))
        csv_path = summary_path.parent / "paper_trades.csv"
        if not csv_path.exists():
            continue
        with csv_path.open("r", encoding="utf-8", newline="") as handle:
            for row in csv.DictReader(handle):
                row.update({"exchange": exchange, "symbol": symbol,
                            "market_type": summary.get("market_type", "unknown")})
                row["trade_id"] = make_trade_id(exchange, symbol, row)
                row["exit_ms"] = parse_ms(row.get("exit_t"))
                row["entry_ms"] = parse_ms(row.get("entry_t"))
                trades.append(row)
    return latest, trades, watermarks

def pct(value):
    try:
        return f"{float(value) * 100:+.3f}%"
    except (TypeError, ValueError):
        return "نامشخص"

def money(value):
    try:
        return f"{float(value):+,.2f}"
    except (TypeError, ValueError):
        return "نامشخص"

def trade_message(row):
    fee = 2 * float(row.get("fee_rate_per_side") or 0)
    forced = "بله" if str(row.get("forced_regime_exit", "")).lower() in ("true", "1", "yes") else "خیر"
    return "\n".join([
        "🔔 معامله PAPER بسته شد",
        f"بازار: {row['exchange']} | {row['symbol']} ({row.get('market_type', 'unknown')})",
        f"رژیم: {row.get('regime', 'نامشخص')} | استراتژی: {row.get('strategy', 'نامشخص')} | جهت: {row.get('side', 'نامشخص')}",
        f"ورود: {fmt_time(row.get('entry_ms'))} @ {row.get('entry_price', '؟')}",
        f"خروج: {fmt_time(row.get('exit_ms'))} @ {row.get('exit_price', '؟')}",
        f"بازده ناخالص: {pct(row.get('gross_ret'))} | بازده خالص: {pct(row.get('net_ret'))}",
        f"کارمزد رفت‌وبرگشت: {pct(fee)} | لغزش: {pct(row.get('slippage_round_trip'))} | فاندینگ: {pct(row.get('funding_cost'))}",
        f"سود/زیان شبیه‌سازی: {money(row.get('pnl'))} | موجودی: {money(row.get('equity_before'))} ← {money(row.get('equity_after'))}",
        f"خروج اجباری با تغییر رژیم: {forced}",
        "⚠️ این رویداد شبیه‌سازی PAPER است؛ سفارش واقعی ارسال نشده است."
    ])

def bale_send(message):
    token, chat = os.environ.get("BALE_BOT_TOKEN", "").strip(), os.environ.get("BALE_CHAT_ID", "").strip()
    if not token or not chat:
        raise RuntimeError("BALE_BOT_TOKEN / BALE_CHAT_ID are not configured.")
    body = json.dumps({"chat_id": chat, "text": message[:3500]}, ensure_ascii=False).encode()
    req = urllib.request.Request(f"https://tapi.bale.ai/bot{token}/sendMessage", data=body,
                                 headers={"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(req, timeout=25) as response:
        result = json.loads(response.read().decode("utf-8"))
    if result.get("ok") is False:
        raise RuntimeError("Bale rejected sendMessage.")
    return True

def send_trade_reports(trades, watermarks, state, state_path, send=bale_send):
    known = set(state.get("processed_trade_ids", []))
    if not state.get("initialized"):
        known.update(row["trade_id"] for row in trades)
        state["processed_trade_ids"] = list(known)[-MAX_IDS:]
        state["market_watermarks_ms"] = watermarks
        state["initialized"] = True
        state["baseline_trade_count"] = len(trades)
        save_state(state_path, state)
        send("🧭 ایجنت گزارش‌دهی بله فعال شد.\n"
             f"مبنای اولیه ثبت شد: {len(trades)} معامله تاریخی PAPER اعلان تکی نمی‌گیرند تا پیام انبوه ایجاد نشود.\n"
             "از چرخه‌های بعد، هر معامله آزمایشی جدید جداگانه گزارش خواهد شد.")
        return 0
    previous = state.get("market_watermarks_ms", {})
    new_rows = [r for r in trades if r.get("exit_ms")
                and r["exit_ms"] > int(previous.get(r["exchange"] + "|" + r["symbol"], 0))
                and r["trade_id"] not in known]
    new_rows.sort(key=lambda r: (r["exit_ms"], r["exchange"], r["symbol"]))
    sent = 0
    for row in new_rows:
        send(trade_message(row))
        known.add(row["trade_id"])
        state["processed_trade_ids"] = list(known)[-MAX_IDS:]
        state.setdefault("daily_trade_events", []).append({
            "trade_id": row["trade_id"], "reported_at": now_utc().isoformat(),
            "pnl": float(row.get("pnl") or 0), "net_ret": float(row.get("net_ret") or 0),
            "exchange": row["exchange"], "symbol": row["symbol"],
            "strategy": row.get("strategy"), "regime": row.get("regime")})
        save_state(state_path, state)
        sent += 1
    for key, stamp in watermarks.items():
        previous[key] = max(int(previous.get(key, 0)), int(stamp))
    state["market_watermarks_ms"] = previous
    state["processed_trade_ids"] = list(known)[-MAX_IDS:]
    save_state(state_path, state)
    return sent

def alert_details(summary):
    failures = summary.get("failures", [])
    completed = {row.get("exchange") for row in summary.get("exchanges_completed", [])}
    missing = sorted(set(summary.get("exchanges_requested", [])) - completed)
    details = [f"{r.get('exchange')}: {r.get('error', 'failed')}" for r in failures]
    details.extend("بازار بدون نتیجه: " + name for name in missing)
    signature = hashlib.sha256("|".join(sorted(details)).encode()).hexdigest() if details else None
    return signature, details

def strategy_change_alert(previous, current):
    old_rows = previous.get("market_regime_status", [])
    new_rows = current.get("market_regime_status", [])
    if not old_rows or not new_rows:
        return []
    def flatten(rows):
        result = {}
        for market in rows:
            prefix = market.get("exchange", "?") + "|" + market.get("symbol", "?")
            for regime, details in market.get("regimes", {}).items():
                result[prefix + "|" + regime] = details
        return result
    before, after = flatten(old_rows), flatten(new_rows)
    changes = []
    for key in sorted(set(before) | set(after)):
        if before.get(key) != after.get(key):
            old = before.get(key, {})
            new = after.get(key, {})
            old_names = old.get("strategies") or ([old.get("strategy")] if old.get("strategy") else [])
            new_names = new.get("strategies") or ([new.get("strategy")] if new.get("strategy") else [])
            changes.append(
                key + ": " + str(old.get("status", "بدون سابقه")) + "/" +
                (",".join(old_names) or "—") + " → " +
                str(new.get("status", "حذف‌شده")) + "/" +
                (",".join(new_names) or "—")
            )
    return changes[:12]


def daily_digest(state):
    cutoff = now_utc() - timedelta(hours=24)
    events, retained = [], []
    for event in state.get("daily_trade_events", []):
        try:
            created = datetime.fromisoformat(event["reported_at"].replace("Z", "+00:00"))
        except (KeyError, ValueError):
            continue
        if created >= cutoff:
            events.append(event)
            retained.append(event)
    state["daily_trade_events"] = retained
    pnl = sum(float(e.get("pnl", 0)) for e in events)
    wins = sum(float(e.get("pnl", 0)) > 0 for e in events)
    losses = sum(float(e.get("pnl", 0)) < 0 for e in events)
    summary = state.get("latest_summary", {})
    lines = ["📊 گزارش روزانه Price_bot — PAPER ONLY",
             "بازه: ۲۴ ساعت گذشته | " + now_utc().strftime("%Y-%m-%d %H:%M UTC"),
             f"معاملات آزمایشی جدید: {len(events)} | مثبت: {wins} | منفی: {losses}",
             f"مجموع سود/زیان شبیه‌سازی: {money(pnl)}", "", "وضعیت آخرین چرخه پژوهش:"]
    for row in summary.get("exchanges_completed", []):
        fee_label = f"{pct(row.get('fee_rate_per_side'))}/side ({row.get('fee_source', 'unknown')})"
        lines.append(f"• {row.get('exchange')} {row.get('symbol')}: "
                     f"رژیم‌های فعال={','.join(row.get('selected_regimes', [])) or 'هیچ‌کدام'}؛ "
                     f"معاملات replay={row.get('paper_trades', 0)}؛ بازده holdout={pct(row.get('paper_return'))}؛ "
                     f"کارمزد هر سمت={fee_label}")
    for row in summary.get("failures", []):
        lines.append(f"⚠️ {row.get('exchange')}: {row.get('error', 'ناموفق')}")
    for market in summary.get("market_regime_status", []):
        for regime, details in market.get("regimes", {}).items():
            selected = details.get("strategies") or ([details.get("strategy")] if details.get("strategy") else [])
            lines.append(f"  ↳ {market.get('exchange')} {market.get('symbol')} / {regime}: "
                         f"{details.get('status')} — {', '.join(selected) or 'بدون استراتژی واجد شرایط'}")
    if not summary.get("exchanges_completed"):
        lines.append("هنوز خلاصه موفقی از چرخه پژوهش در دسترس نیست.")
    lines.append("این گزارش شبیه‌سازی است؛ هیچ سفارش واقعی ارسال نشده است.")
    return "\n".join(lines)

def run(args):
    read_required_project_documents(ROOT)
    state_path = Path(args.state_file)
    state = load_state(state_path)
    if args.event_type == "workflow_run":
        if args.run_conclusion != "success":
            run_id = str(args.run_id or "unknown")
            if run_id not in state.get("reported_run_ids", []):
                bale_send("🚨 چرخه پژوهش Price_bot ناموفق شد.\n"
                          f"Run ID: {run_id}\nنتیجه GitHub Actions: {args.run_conclusion}\n"
                          "هیچ سفارش واقعی ارسال نشده است؛ لاگ workflow باید بررسی شود.")
                state.setdefault("reported_run_ids", []).append(run_id)
                state["reported_run_ids"] = state["reported_run_ids"][-500:]
                save_state(state_path, state)
            return 0
        if not args.artifact_dir:
            raise ValueError("Successful workflow_run requires --artifact-dir.")
        summary, trades, watermarks = read_artifact(args.artifact_dir)
        count = send_trade_reports(trades, watermarks, state, state_path)
        changes = strategy_change_alert(state.get("latest_summary", {}), summary)
        if changes:
            bale_send("🔄 تغییر در انتخاب استراتژی‌های رژیمی Price_bot\n" +
                      "\n".join(changes) + "\nاین تغییر مربوط به انتخاب پژوهشی PAPER است، نه تغییر سفارش زنده.")
        state["latest_summary"] = summary
        signature, details = alert_details(summary)
        if signature and signature != state.get("last_alert_signature"):
            bale_send("⚠️ هشدار چرخه پژوهش Price_bot\n" + "\n".join(details) + "\nحالت اجرا: PAPER ONLY")
            state["last_alert_signature"] = signature
        elif not signature:
            state.pop("last_alert_signature", None)
        if args.run_id:
            state.setdefault("reported_run_ids", []).append(str(args.run_id))
            state["reported_run_ids"] = state["reported_run_ids"][-500:]
        state["last_trade_notification_count"] = count
        save_state(state_path, state)
        print(f"REPORTING_AGENT: new_trade_notifications={count}")
        return 0
    today = now_utc().date().isoformat()
    if state.get("last_daily_report_date") != today:
        bale_send(daily_digest(state))
        state["last_daily_report_date"] = today
        save_state(state_path, state)
        print("REPORTING_AGENT: daily_digest_sent")
    else:
        print("REPORTING_AGENT: daily_digest_already_sent")
    return 0

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--event-type", choices=("workflow_run", "schedule"), required=True)
    parser.add_argument("--run-conclusion", default="success")
    parser.add_argument("--run-id", default="")
    parser.add_argument("--artifact-dir", default="")
    parser.add_argument("--state-file", default=str(DEFAULT_STATE))
    args = parser.parse_args()
    try:
        return run(args)
    except Exception as exc:
        print("TRADE_REPORTING_AGENT_ERROR: " + str(exc), file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
