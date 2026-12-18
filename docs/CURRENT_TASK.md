# کار جاری Price_bot

## کار جاری
- عنوان: تکمیل ممیزی عملیاتی ضدفراموشی پس از ادغام تزریق کامل زمینه و Watchdog bootstrap.
- وضعیت زمینه مدل: PR #83 با merge commit f8ccae3f1090faed4842dca166dd29f18ba5b9fc ادغام شد؛ CI run 50268405463، 109 تست/7 suite PASS؛ regression test تزریق کامل STATE/PLAN/CURRENT_TASK موفق.
- پوشش CI اسناد: PR #84 با merge commit 64c877d1396f0ea9423f0c8f0113e7bdd00b1d7e ادغام شد؛ CI run 50269256641، 110 تست/7 suite PASS؛ تغییر اسناد مرجع و AGENTS/Copilot اکنون CI را trigger می‌کند. PR #85 نیز با merge commit ae44b68cad7747822b88c6951e9d740a9a62dd3e ادغام و read-back شد.
- Watchdog: run 50269397109 (push bootstrap) موفق؛ پنج سند PASS، poller stale به مدت 3,463 ثانیه تشخیص داده و همان bale_chat.yml را dispatch کرد. Bale run 50269417506 نیز success شد؛ Health Monitor و پردازش فرمان‌ها PASS.
- وضعیت پیام‌ها: .bale_state.json offset=66؛ آخرین update_id=65/message_id=2071؛ در این اجرای جدید update تازه‌ای پردازش نشد.
- محدوده: ضدفراموشی و PAPER ONLY؛ بدون سفارش، حساب، credential، Secret یا تغییر مسیر معاملاتی.

## کار تکمیل‌شده
- گیت پنج‌سندی fail-closed، اعتبار STATE، بودجه منبع و CURRENT_TASK یکتا/غیرخالی.
- گیت مستقیم Gateway پیش از credential/network؛ گیت Workflow تشخیصی Groq/Z.ai پیش از provider request.
- AGENTS.md و Copilot instructions؛ journal/offset اتمیک و at-most-once recovery.
- PR #77: CI run 50262806699، 102 تست PASS.
- PR #79: CI run 50263411317، 103 تست PASS؛ probe run 50263510795، Groq PASS و یک Z.ai fallback PASS.
- PR #80: CI run 50263993876، 107 تست PASS؛ E2E Bale-05 موفق.
- PR #83: CI run 50268405463، 109 تست PASS؛ تزریق کامل اسناد جاری به prompt تأیید و ادغام شد.
- PR #84: CI run 50269256641، 110 تست PASS؛ CI path filters و Watchdog bootstrap/dispatch محدود ادغام شدند.

## موارد باز
1. schedule واقعی Watchdog/Bale هنوز اثبات نشده؛ bootstrap push موفق است، اما schedule run مستقل لازم است.
2. چند اجرای مستقل موفق Z.ai برای اثبات پایداری.
3. fault-injection فقط در محیط ایزوله؛ state تولیدی دستکاری نشود.
4. اثبات بارگذاری پنج سند در هر عامل خارجی؛ تا آن زمان compliance آن‌ها OPEN است.

## اقدام بعدی
از GitHub Actions اجرای schedule مستقل Watchdog و Bale را پایش کن؛ سپس Z.ai را در چند اجرای مستقل read-only ارزیابی کن و fault-injection را فقط در fixture ایزوله نگه دار. تا بسته‌شدن موارد باز، T1/T3 و اتصال ابزارها شروع نشوند.
