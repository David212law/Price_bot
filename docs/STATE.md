# وضعیت جاری پروژه Price_bot

> آخرین به‌روزرسانی: 2026-12-18 (UTC)
> اعتبار: تا 2026-12-21؛ پس از آن پنج سند مرجع دوباره خوانده و اعتبار این خلاصه بازبینی شود.
> مرجع نهایی: PROJECT_CONTROL.md و PROJECT_PLAN.md؛ پنج سند مرجع در شاخه هدف. این فایل خلاصه وضعیت است، نه جایگزین اسناد اصلی.

## مأموریت
پژوهش و PAPER قابل ممیزی، ابزارمحور و کم‌کد برای Aster، Hyperliquid، KuCoin و Wallex؛ معامله واقعی، برداشت و تغییر مجوز حساب ممنوع است.

## ضدفراموشی — وضعیت اثبات‌شده
- گیت مشترک `scripts/project_control.py` هر پنج سند را کامل می‌خواند و در ورودی‌های عملیاتی/تشخیصی fail-closed اعتبار، بودجه، انقضا و کامل بودن CURRENT_TASK را بررسی می‌کند.
- گیت در Control Center، Health Monitor، reporting agent، automated PAPER و Bale Gateway اجرا می‌شود؛ Gateway پیش از credential/network گیت می‌شود.
- Gateway journal، ثبت in_progress، offset پس از تعیین تکلیف، atomic state و recovery at-most-once دارد؛ آزمون‌های ایزوله fault/recovery در CI PASS شده‌اند.
- PRهای #83/#84 و #89 تا #91 شواهد تزریق کامل context، inventory و تست‌های regression را ثبت کرده‌اند؛ CIهای گزارش‌شده 113 تست/7 suite را PASS کرده‌اند.
- Bale E2E-05 و E2E-04 مسیر deterministic_read_only_audit را پوشش دادند؛ مسیر عادی LLM/tool-call همچنان OPEN است.
- E2E-04 با run `50327046479` از نوع workflow_dispatch موفق شد؛ Health Monitor PASS و Gateway state برابر update_id=66/message_id=2076/status=completed/offset=67 بود. گزارش اصلاح‌شده با PR #93 در main قرار دارد.
- آخرین شواهد schedule: PAPER run `50321669487` موفق؛ cadence مستقل Bale و Watchdog هنوز اثبات نشده است.
- عدم فراموشی مطلق یا تبعیت تمام عامل‌های خارجی تضمین‌شده نیست؛ فقط مسیرهای آزموده‌شده compliant محسوب می‌شوند.

## ساده‌سازی مرکز فرماندهی — وضعیت
- main مبنا: `61ba6cfa054899c23f19c0742d96f3de3817cc6b`.
- `control_center.py` حدود 1064 خط و چندمسئولیتی است؛ Gateway مسئول دریافت پیام و بازیابی است و باید از منطق مدل جدا بماند.
- شاخه آزمایشی `refactor/control-center-modularization-20261218` برای جداسازی تدریجی ماژول‌ها ایجاد شده است.
- مرحله 1: انتقال صرفاً منطق pure ساخت context به `scripts/control_center_context.py`؛ بدون تغییر رفتار/provider/workflow/Gateway/PAPER. CI اول markerهای اجباری STATE و CI دوم ثابت MAX_PROVIDER_REQUEST_BYTES را به‌درستی بررسی کردند؛ هر دو مشکل اصلاح شدند. CI run `50332581283` روی head `f32d27131833f2acc6418818c417f445568b7f56` موفق شد: 7 suite/113 tests و هر دو مرحله compile PASS.
- نقشه مراحل بعد در `docs/CONTROL_CENTER_ARCHITECTURE.md` ثبت شده؛ استخراج Provider و GitHub adapter هنوز انجام نشده و OPEN است.

## موارد باز
1. آزمون واقعی مسیر عادی LLM/tool-call در Bale و تشخیص Provider/model واقعی.
2. چند اجرای مستقل Z.ai/Nabeghe و اثبات پایداری fallback.
3. schedule مستقل Bale، Watchdog و PAPER؛ cadence پایدار هنوز ثابت نشده.
4. اثبات compliance عامل‌های خارجی با receipt/hash/version.
5. تکمیل و آزمون مراحل 2 تا 4 ساده‌سازی؛ تا قبل از CI و بررسی، main بدون تغییر می‌ماند.

## قواعد حیاتی
- هیچ معامله واقعی مجاز نیست؛ فقط سبد رژیم جاری فعال باشد. PAPER ONLY؛ هیچ سفارش واقعی، برداشت، انتقال وجه یا تغییر حساب مجاز نیست.
- Secret/credential خوانده یا چاپ نشود.
- پیش از هر اقدام، پنج سند شاخه هدف و مجوز همان اقدام بررسی شود؛ اقدامات مهم پیش/پس در action_ledger ثبت شوند.
- CI، فعال بودن Workflow یا یک schedule موفق به‌تنهایی اثبات cadence یا موفقیت مسیر مدل نیست.
- حافظه مکالمه و خلاصه مدل مرجع وضعیت نیستند؛ هر جلسه کاری با خواندن اسناد شاخه هدف آغاز شود.
- فایل‌های اجباری: PROJECT_CONTROL.md، PROJECT_PLAN.md، docs/STATE.md، docs/PLAN.md، docs/CURRENT_TASK.md.

## فایل‌های اجباری برای مطالعه
1. PROJECT_CONTROL.md
2. PROJECT_PLAN.md
3. docs/STATE.md
4. docs/PLAN.md
5. docs/CURRENT_TASK.md
