# کار جاری Price_bot

## کار جاری
- عنوان: بازبینی نهایی ساده‌سازی مرکز فرماندهی و آماده‌سازی PR #94 برای تصمیم مالک.
- وضعیت پیاده‌سازی: مراحل 1 تا 4 در شاخه `refactor/control-center-modularization-20261218` تکمیل شده‌اند.
- مبنای main: `61ba6cfa054899c23f19c0742d96f3de3817cc6b`؛ main هنوز تغییر نکرده است.
- مجوز: درخواست صریح مالک برای ساده‌سازی؛ تغییرات فقط در شاخه آزمایشی. ادغام خودکار طبق PROJECT_CONTROL ممنوع است.
- محدوده تغییر: `control_center.py` به 331 خط کاهش یافته و مسئولیت‌ها به چهار ماژول context، Provider، GitHub و audit/report منتقل شده‌اند.
- آزمون نهایی: CI run `50334525419`، head=`7cf2492bb633fcbd25ef71706724704f0a045a13`، 7 suite/114 tests PASS؛ هر دو compile stage PASS.
- هیچ تغییر در Gateway، workflow/cron، Secret، provider settings، tool allowlist یا PAPER engine انجام نشده است.

## موارد تکمیل‌شده
- مرحله 1: `scripts/control_center_context.py`؛ CI run `50332581283`، 113 tests PASS.
- مرحله 2: `scripts/control_center_providers.py`؛ CI run `50333191251`، 114 tests PASS.
- مرحله 3: `scripts/control_center_github.py`؛ CI run `50333606838`، 114 tests PASS.
- مرحله 4: `scripts/control_center_audit.py` و انتقال provider diagnostics؛ CI run `50334525419`، 114 tests PASS.
- نقشه معماری، STATE، PLAN، CURRENT_TASK و action_ledger در شاخه به‌روز شده‌اند.

## موارد باز
1. بازبینی نهایی diff و read-back مستقیم تمام فایل‌های تغییرکرده از شاخه.
2. PR #94 باید توسط مالک بازبینی و در صورت تأیید ادغام شود؛ دستیار آن را خودکار ادغام نمی‌کند.
3. آزمون LLM/tool-call واقعی Bale، provider reliability، schedule cadence و compliance عامل خارجی موضوعات جدا و OPEN هستند.

## اقدام بعدی
- diff نهایی PR #94 و CI آخرین head را بررسی کن.
- اطمینان حاصل کن فقط فایل‌های مجاز تغییر کرده‌اند و پنج سند در محدوده بودجه/اعتبار هستند.
- PR را برای تصمیم مالک آماده نگه دار؛ main تا ادغام مجاز بدون تغییر بماند.
