# کار جاری Price_bot

## کار جاری
- عنوان: تکمیل ممیزی ضدفراموشی با رفع نقص تزریق زمینه مدل و اثبات اجرای Watchdog Bale.
- دلیل: گیت محلی پنج سند را کامل می‌خواند، اما prompt مدل فقط excerpt می‌گیرد؛ STATE فعلی 6,870 و PLAN فعلی 8,642 کاراکتر است، بالاتر از سقف تزریق 4,000 و 4,500. در نتیجه مدل همه متن جاری را نمی‌بیند.
- محدوده فعلی: شاخه fix/complete-anti-forgetting-context-20261218؛ فشرده‌سازی STATE/PLAN/CURRENT_TASK و تستی که ثابت کند سه سند کامل وارد prompt می‌شوند. PAPER ONLY؛ بدون سفارش، حساب، credential، Secret یا تغییر workflow معاملاتی.
- وضعیت main: PR #77/#79/#80 ادغام و CI تا 107 تست PASS؛ E2E Bale-05 موفق. Watchdog در commit fdd16c96c8a5f6fb2ad76708cd7bf7b07c9aaa9e روی main active است، اما check-run و اجرای خودش هنوز مشاهده نشده است.

## کار تکمیل‌شده
- گیت مشترک پنج‌سندی، اعتبار STATE، بودجه منبع و CURRENT_TASK یکتا/غیرخالی در scripts/project_control.py.
- گیت مستقیم Gateway پیش از credential/network؛ گیت Workflow تشخیصی Groq/Z.ai پیش از provider request.
- AGENTS.md و Copilot instructions؛ journal/offset اتمیک و at-most-once recovery.
- PR #77: CI run 50262806699، 102 تست PASS.
- PR #79: CI run 50263411317، 103 تست PASS؛ probe run 50263510795، Groq PASS و یک Z.ai fallback PASS.
- PR #80: CI run 50263993876، 107 تست PASS؛ E2E Bale-05: update_id=65، message_id=2071، completed، offset=66.
- Watchdog schedule برای poller موجود Bale افزوده شد؛ تست فعلی آن فقط static/unit است و هنوز run واقعی ندارد.

## موارد باز
1. تکمیل و آزمون تزریق کامل STATE/PLAN/CURRENT_TASK در prompt.
2. اجرای CI روی تغییرات Watchdog و مشاهده schedule/run واقعی؛ آخرین Bale schedule موجود 50221023235 در 03:57:34Z است.
3. اثبات پایداری Z.ai با چند اجرای مستقل؛ یک موفقیت کافی نیست.
4. fault-injection زنده روی state تولیدی انجام نشود؛ فقط محیط ایزوله و fixture.
5. تبعیت عامل خارجی تا زمان اثبات بارگذاری پنج سند OPEN بماند.

## اقدام بعدی
پس از فشرده‌سازی اسناد، regression test را اضافه کن، PR بساز و CI را بررسی کن. سپس فقط با شواهد GitHub، Watchdog و schedule Bale را پایش کن. تا بسته‌شدن موارد باز، T1/T3 و اتصال ابزارها شروع نشوند.
