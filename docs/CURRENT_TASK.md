# کار جاری Price_bot

## کار جاری
- عنوان: تکمیل ممیزی عملیاتی ضدفراموشی پس از ادغام اصلاح تزریق کامل زمینه مدل.
- وضعیت زمینه مدل: PR #83 با merge commit f8ccae3f1090faed4842dca166dd29f18ba5b9fc ادغام شد؛ CI run 50268405463 / job 155044221558 موفق؛ 109 تست در 7 suite PASS. regression test تأیید کرد STATE/PLAN/CURRENT_TASK کامل و بدون excerpt وارد prompt می‌شوند.
- اندازه اسناد main: STATE=2,634 کاراکتر/38 خط؛ PLAN=4,403؛ CURRENT_TASK باید زیر 5,500 بماند. سقف‌های تزریق 4,000/4,500/5,500 هستند.
- وضعیت Watchdog: در main active و تست ایستای آن PASS است؛ هنوز run واقعی خودش یا schedule جدید Bale مشاهده نشده.
- محدوده: فقط ضدفراموشی و پایش PAPER ONLY؛ بدون سفارش، حساب، credential، Secret یا تغییر مسیر معاملاتی.

## کار تکمیل‌شده
- گیت پنج‌سندی fail-closed، اعتبار STATE، بودجه منبع و CURRENT_TASK یکتا/غیرخالی.
- گیت مستقیم Gateway پیش از credential/network؛ گیت Workflow تشخیصی Groq/Z.ai پیش از provider request.
- AGENTS.md و Copilot instructions؛ journal/offset اتمیک و at-most-once recovery.
- PR #77: CI run 50262806699، 102 تست PASS.
- PR #79: CI run 50263411317، 103 تست PASS؛ probe run 50263510795، Groq PASS و یک Z.ai fallback PASS.
- PR #80: CI run 50263993876، 107 تست PASS؛ E2E Bale-05: update_id=65، message_id=2071، completed، offset=66.
- PR #83: CI run 50268405463، 109 تست/7 suite PASS؛ test_live_core_documents_fit_and_are_fully_injected موفق؛ ادغام شد.

## موارد باز
1. مشاهده اجرای schedule واقعی Watchdog و Bale؛ آخرین Bale schedule شناخته‌شده 50221023235 در 03:57:34Z است.
2. چند اجرای مستقل موفق Z.ai برای اثبات پایداری.
3. fault-injection فقط در محیط ایزوله؛ state تولیدی دستکاری نشود.
4. اثبات بارگذاری پنج سند در هر عامل خارجی؛ تا آن زمان compliance آن‌ها OPEN است.

## اقدام بعدی
از GitHub Actions شواهد جدید schedule و Watchdog را پایش کن؛ سپس Z.ai را در چند اجرای مستقل read-only ارزیابی کن و fault-injection را فقط در fixture ایزوله نگه دار. تا بسته‌شدن این موارد، T1/T3 و اتصال ابزارها شروع نشوند.
