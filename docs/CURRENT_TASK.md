# کار جاری Price_bot

## کار جاری
- عنوان: تکمیل ممیزی ضدفراموشی با رفع نقص تزریق زمینه مدل و اثبات اجرای Watchdog Bale.
- دلیل: گیت محلی پنج سند را کامل می‌خواند، اما prompt مدل فقط excerpt می‌گرفت؛ STATE و PLAN از سقف تزریق بیشتر بودند. این PR اسناد جاری را زیر سقف می‌آورد و ورود کامل آن‌ها به prompt را آزمون می‌کند.
- محدوده: PR #83، شاخه fix/complete-anti-forgetting-context-20261218؛ فقط اسناد جاری و تست prompt. PAPER ONLY؛ بدون سفارش، حساب، credential، Secret یا تغییر workflow معاملاتی.
- وضعیت PR: open؛ head=858eec233b6a7daad870e578c02be604973e9685؛ برای این head هنوز check-run ثبت نشده است.
- وضعیت main: PRهای #77/#79/#80 ادغام و CI تا 107 تست PASS؛ E2E Bale-05 موفق. Watchdog در commit fdd16c96c8a5f6fb2ad76708cd7bf7b07c9aaa9e روی main active است، اما check-run و اجرای خودش هنوز مشاهده نشده است.

## کار تکمیل‌شده
- گیت مشترک پنج‌سندی، اعتبار STATE، بودجه منبع و CURRENT_TASK یکتا/غیرخالی در scripts/project_control.py.
- گیت مستقیم Gateway پیش از credential/network؛ گیت Workflow تشخیصی Groq/Z.ai پیش از provider request.
- AGENTS.md و Copilot instructions؛ journal/offset اتمیک و at-most-once recovery.
- PR #77: CI run 50262806699، 102 تست PASS.
- PR #79: CI run 50263411317، 103 تست PASS؛ probe run 50263510795، Groq PASS و یک Z.ai fallback PASS.
- PR #80: CI run 50263993876، 107 تست PASS؛ E2E Bale-05: update_id=65، message_id=2071، completed، offset=66.
- PR #83: STATE=2,634 کاراکتر/38 خط؛ PLAN=4,403؛ CURRENT_TASK=حدود 2,200؛ regression test تزریق کامل سه سند به prompt اضافه شد.

## موارد باز
1. اجرای CI روی آخرین head PR #83؛ پس از merge، read-back مستقیم از main و بررسی عدم excerpt.
2. اجرای CI و schedule واقعی Watchdog Bale؛ آخرین Bale schedule مشاهده‌شده 50221023235 در 03:57:34Z است.
3. اثبات پایداری Z.ai با چند اجرای مستقل؛ یک موفقیت کافی نیست.
4. fault-injection روی state تولیدی انجام نشود؛ فقط محیط ایزوله و fixture.
5. تبعیت عامل خارجی تا زمان اثبات بارگذاری پنج سند OPEN بماند.

## اقدام بعدی
CI آخرین head PR #83 را بررسی کن؛ در صورت موفقیت، فقط طبق قواعد مجوز merge عمل و سپس main را read-back کن. بعد Watchdog و schedule Bale و پایداری Z.ai را با شواهد مستقل پایش کن. تا بسته‌شدن موارد باز، T1/T3 و اتصال ابزارها شروع نشوند.
