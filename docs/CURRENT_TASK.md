# کار جاری Price_bot

## کار جاری
- عنوان: تکمیل حاکمیت ضدفراموشی؛ پس از تثبیت تزریق کامل زمینه مدل، تضمین کن هر تغییر سند مرجع یا دستورالعمل عامل‌ها CI را اجرا کند.
- وضعیت زمینه مدل: PR #83 با merge commit f8ccae3f1090faed4842dca166dd29f18ba5b9fc ادغام شد؛ CI run 50268405463 / job 155044221558 موفق؛ 109 تست در 7 suite PASS. regression test تأیید کرد STATE/PLAN/CURRENT_TASK کامل و بدون excerpt وارد prompt می‌شوند.
- اندازه اسناد main: STATE=2,664 کاراکتر/37 خط؛ PLAN باید زیر 4,500؛ CURRENT_TASK زیر 5,500. سقف‌های تزریق 4,000/4,500/5,500 هستند.
- محدوده فعلی: PR مستندسازی/CI؛ فقط کنترل triggerهای CI برای PROJECT_CONTROL، PROJECT_PLAN، STATE، PLAN، CURRENT_TASK، AGENTS و Copilot instructions. هیچ workflow معاملاتی، Secret، credential، account، provider، PAPER یا سفارش تغییر نمی‌کند.

## کار تکمیل‌شده
- گیت پنج‌سندی fail-closed، اعتبار STATE، بودجه منبع و CURRENT_TASK یکتا/غیرخالی.
- گیت مستقیم Gateway پیش از credential/network؛ گیت Workflow تشخیصی Groq/Z.ai پیش از provider request.
- AGENTS.md و Copilot instructions؛ journal/offset اتمیک و at-most-once recovery.
- PR #77: CI run 50262806699، 102 تست PASS.
- PR #79: CI run 50263411317، 103 تست PASS؛ probe run 50263510795، Groq PASS و یک Z.ai fallback PASS.
- PR #80: CI run 50263993876، 107 تست PASS؛ E2E Bale-05: update_id=65، message_id=2071، completed، offset=66.
- PR #83: CI run 50268405463، 109 تست/7 suite PASS؛ test_live_core_documents_fit_and_are_fully_injected موفق؛ ادغام شد.

## موارد باز
1. PR #84: CI روی triggerهای اسناد مرجع و Watchdog bootstrap؛ پس از PASS، merge و read-back main.
2. Watchdog در main active است؛ PR #84 workflow_dispatch و push محدود به فایل خودش را اضافه می‌کند تا پس از merge اجرای bootstrap قابل بررسی ایجاد شود. اجرای schedule واقعی هنوز مشاهده نشده.
3. اثبات پایداری Z.ai با چند اجرای مستقل؛ یک موفقیت کافی نیست.
4. fault-injection فقط در محیط ایزوله؛ state تولیدی دستکاری نشود.
5. تبعیت عامل خارجی تا زمان اثبات بارگذاری پنج سند OPEN بماند.

## اقدام بعدی
CI تغییرات trigger و تست جدید را بررسی کن؛ در صورت PASS، PR را طبق قواعد ادغام کن و main را read-back کن. سپس Watchdog/schedule Bale و Z.ai را با شواهد مستقل پایش کن. تا بسته‌شدن موارد باز، T1/T3 و اتصال ابزارها شروع نشوند.
