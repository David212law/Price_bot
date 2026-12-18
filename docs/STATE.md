# وضعیت جاری پروژه Price_bot

> آخرین به‌روزرسانی: 2026-12-18 (UTC)
> اعتبار: تا 2026-12-21؛ پس از آن پنج سند مرجع دوباره خوانده و اعتبار این خلاصه بازبینی شود.
> مرجع نهایی: PROJECT_CONTROL.md و PROJECT_PLAN.md؛ پنج سند مرجع در شاخه هدف. این فایل خلاصه است، نه جایگزین اسناد اصلی.

## مأموریت
پژوهش و PAPER قابل ممیزی، ابزارمحور و کم‌کد برای Aster، Hyperliquid، KuCoin و Wallex؛ هیچ معامله واقعی مجاز نیست.

## ضدفراموشی — وضعیت اثبات‌شده
- گیت مشترک `scripts/project_control.py` هر پنج سند را کامل می‌خواند و در ورودی‌های عملیاتی/تشخیصی fail-closed اعتبار، بودجه، انقضا و کامل بودن CURRENT_TASK را بررسی می‌کند.
- گیت در Control Center، Health Monitor، reporting agent، automated PAPER و Bale Gateway اجرا می‌شود؛ Gateway پیش از credential/network گیت می‌شود.
- Gateway journal، ثبت in_progress، offset پس از تعیین تکلیف، atomic state و recovery at-most-once دارد؛ آزمون‌های fault/recovery در CI PASS شده‌اند.
- PRهای #83/#84 و #89 تا #93 شواهد تزریق context، inventory، E2E و regression را ثبت کرده‌اند.
- Bale E2E-05 و E2E-04 مسیر deterministic_read_only_audit را پوشش دادند؛ مسیر عادی LLM/tool-call و provider/model واقعی Bale همچنان OPEN است.
- E2E-04 با run `50327046479` موفق شد؛ Health Monitor PASS و Gateway state برابر update_id=66/message_id=2076/status=completed/offset=67 بود.
- آخرین شواهد schedule: PAPER run `50321669487` موفق؛ cadence مستقل Bale و Watchdog هنوز اثبات نشده است.
- عدم فراموشی مطلق یا تبعیت تمام عامل‌های خارجی تضمین‌شده نیست؛ فقط مسیرهای آزموده‌شده compliant محسوب می‌شوند.

## ساده‌سازی مرکز فرماندهی — وضعیت
- main مبنا: `61ba6cfa054899c23f19c0742d96f3de3817cc6b`.
- شاخه: `refactor/control-center-modularization-20261218`؛ PR #94 باز و main دست‌نخورده است.
- مراحل 1 تا 4 در شاخه تکمیل و CI شده‌اند: context، Provider، GitHub adapter، audit/report و provider diagnostics جدا شدند.
- CI نهایی run `50334525419` روی head `7cf2492bb633fcbd25ef71706724704f0a045a13`: 7 suite/114 tests PASS؛ compile control center و research engine PASS.
- `control_center.py` از حدود 1064 خط به 331 خط رسید؛ ماژول‌های جدا: `control_center_context.py`، `control_center_providers.py`، `control_center_github.py`، `control_center_audit.py`.
- هیچ تغییر در Gateway، workflow/cron، Secret، provider settings، allowlist، PAPER engine یا main انجام نشده است؛ ادغام خودکار ممنوع است.

## موارد باز
1. PR #94 از نظر diff و read-back بررسی شد؛ فقط تصمیم مالک برای review/merge باقی است.
2. آزمون واقعی مسیر عادی LLM/tool-call در Bale و تشخیص Provider/model واقعی.
3. چند اجرای مستقل Z.ai/Nabeghe و اثبات پایداری fallback.
4. schedule مستقل Bale، Watchdog و PAPER؛ cadence پایدار هنوز ثابت نشده.
5. اثبات compliance عامل‌های خارجی با receipt/hash/version.

## قواعد حیاتی
- هیچ معامله واقعی مجاز نیست؛ فقط سبد رژیم جاری فعال باشد. PAPER ONLY؛ هیچ سفارش واقعی، برداشت، انتقال وجه یا تغییر حساب مجاز نیست.
- Secret/credential خوانده یا چاپ نشود.
- پیش از هر اقدام، پنج سند شاخه هدف و مجوز همان اقدام بررسی شود؛ اقدامات مهم پیش/پس در action_ledger ثبت شوند.
- CI، فعال بودن Workflow یا یک schedule موفق به‌تنهایی اثبات cadence یا موفقیت مسیر مدل نیست.
- حافظه مکالمه و خلاصه مدل مرجع وضعیت نیستند؛ هر جلسه کاری با خواندن اسناد شاخه هدف آغاز شود.

## فایل‌های اجباری برای مطالعه
1. PROJECT_CONTROL.md
2. PROJECT_PLAN.md
3. docs/STATE.md
4. docs/PLAN.md
5. docs/CURRENT_TASK.md
