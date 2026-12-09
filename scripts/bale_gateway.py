#!/usr/bin/env python3
"""Single authorized Bale ingress for the AI control center."""
import json, os, pathlib, subprocess, sys, urllib.parse, urllib.request

TOKEN=os.environ.get("BALE_BOT_TOKEN","").strip()
OWNER_CHAT=str(os.environ.get("BALE_CHAT_ID","")).strip()
API="https://tapi.bale.ai/bot"+TOKEN
STATE=pathlib.Path(".bale_state.json")

def api(method, payload=None):
    if method == "getUpdates":
        url=API+"/"+method+"?"+urllib.parse.urlencode(payload or {})
        req=urllib.request.Request(url)
    else:
        data=json.dumps(payload or {},ensure_ascii=False).encode()
        req=urllib.request.Request(API+"/"+method,data=data,headers={"Content-Type":"application/json"})
    with urllib.request.urlopen(req,timeout=20) as r: return json.loads(r.read().decode())

def split_report(text, max_chars=3000):
    """Split a report in order without dropping its beginning or ending."""
    remaining=text or "پاسخی تولید نشد."
    chunks=[]
    while remaining:
        if len(remaining)<=max_chars:
            chunks.append(remaining)
            break
        cut=remaining.rfind("\n",0,max_chars)
        if cut<max_chars//2:
            cut=max_chars
        chunks.append(remaining[:cut])
        remaining=remaining[cut:].lstrip("\n")
    return chunks

def send(chat,text):
    text=(text or "پاسخی تولید نشد.")[:3500]
    api("sendMessage",{"chat_id":chat,"text":text})

def route(text):
    text=text.strip()
    if text in ("/start","/help","راهنما"):
        return None, ("مرکز فرماندهی هوشمند فعال است.\n"
          "/price <درخواست> — مدیریت Price_bot\n"
          "/media <درخواست> — مدیریت ساسان مهرگان\n"
          "/status — وضعیت اتصال\n"
          "درخواست بدون پیشوند به Price_bot ارجاع می‌شود.\n"
          "مدیر مرکزی می‌تواند مخزن را جست‌وجو و بخواند، تست‌ها و چرخه PAPER مجاز را اجرا کند و وضعیت ابزارها را نظارت کند.\n"
          "معاملات واقعی و اجرای کد دلخواه ممنوع است؛ ایجنت مستقل و درگاه دریافت بله محافظت‌شده‌اند.")
    if text=="/status": return None,"درگاه بله فعال است؛ درخواست‌ها به مرکز فرماندهی هوشمند هدایت می‌شوند. اجرای ابزارها محدود به فهرست مجاز است."
    if text.startswith("/price "): return "price_bot",text[7:].strip()
    if text.startswith("/media "): return "sasan_media",text[7:].strip()
    if text.startswith("/run "):
        parts=text.split(maxsplit=2)
        if len(parts)<3: return None,"قالب درست: /run price_bot <درخواست> یا /run sasan_media <درخواست>"
        aliases={"price_bot":"price_bot","sasan_media":"sasan_media"}
        if parts[1] not in aliases: return None,"نام پروژه ناشناخته است."
        return aliases[parts[1]],parts[2]
    return "price_bot",text

def main():
    if not TOKEN or not OWNER_CHAT: raise SystemExit("Bale credentials are not configured.")
    try: offset=int(json.loads(STATE.read_text()).get("offset",0))
    except Exception: offset=0
    updates=api("getUpdates",{"offset":offset,"timeout":5}).get("result",[])
    next_offset=offset
    for update in updates:
        uid=int(update.get("update_id",0)); next_offset=max(next_offset,uid+1)
        message=update.get("message") or {}
        chat=str((message.get("chat") or {}).get("id",""))
        text=message.get("text","")
        if not text or chat!=OWNER_CHAT: continue
        project,task=route(text)
        if project is None:
            send(chat,task); continue
        if not task:
            send(chat,"درخواست خالی است. از /help راهنما بگیر."); continue
        send(chat,"درخواست دریافت شد؛ مدیر هوشمند در حال بررسی و استفاده از ابزارهای مجاز است.")
        cmd=[sys.executable,"scripts/control_center.py","analyze","--project",project,"--task",task]
        result=subprocess.run(cmd,capture_output=True,text=True,timeout=360)
        if result.returncode==0:
            marker="REPORT_PATH="
            report_path=next((line.split("=",1)[1].strip() for line in result.stdout.splitlines() if line.startswith(marker)),None)
            report=pathlib.Path(report_path).read_text(encoding="utf-8") if report_path else result.stdout
            for chunk in split_report(report):
                send(chat,chunk)
        else:
            error=(result.stderr or result.stdout or "خطای نامشخص")[-1800:]
            send(chat,"اجرای درخواست کامل نشد:\n"+error)
    STATE.write_text(json.dumps({"offset":next_offset}))

if __name__=="__main__": main()
