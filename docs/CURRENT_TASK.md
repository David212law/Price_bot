# کار جاری Price_bot

## کار جاری
- عنوان: بازیابی schedule متوقف‌شده Watchdog پس از تکمیل ضدفراموشی.
- زمینه مدل: PR #83 ادغام شد؛ CI run 50268405463 با 109 تست/7 suite PASS؛ regression test تزریق کامل STATE/PLAN/CURRENT_TASK موفق.
- پوشش CI: PR #84 ادغام شد؛ CI run 50269256641 با 110 تست/7 suite PASS؛ تغییر اسناد مرجع و AGENTS/Copilot اکنون CI را trigger می‌کند.
- Watchdog bootstrap: run 50269397109 success؛ پنج سند PASS، poller stale به مدت 3,463 ثانیه تشخیص داده و همان bale_chat.yml را dispatch کرد. Bale run 50269417506 نیز success شد؛ Health Monitor و پردازش فرمان‌ها PASS.
- مشکل باقی‌مانده: هیچ schedule event مستقلی برای Watchdog/Bale پس از راه‌اندازی دیده نشده، با وجود active بودن Workflow و موفقیت push/manual. مستندات رسمی GitHub می‌گویند تغییر cron و commit می‌تواند schedule متوقف را restart کند.
- محدوده PR جاری: cron از 3-59/5 به 4-59/5 تغییر می‌کند؛ cadence پنج‌دقیقه‌ای، preflight و threshold 12 دقیقه ثابت می‌ماند. هیچ Secret، credential، account، provider، PAPER یا سفارش تغییر نمی‌کند.

## کار تکمیل‌شده
- گیت پنج‌سندی fail-closed، اعتبار STATE، بودجه منبع و CURRENT_TASK یکتا/غیرخالی.
- گیت Gateway پیش از credential/network؛ گیت Workflow تشخیصی Groq/Z.ai پیش از provider request.
- تزریق کامل STATE/PLAN/CURRENT_TASK به prompt؛ CI regression test PASS.
- PR #77: 102 تست PASS؛ PR #79: 103 تست PASS؛ PR #80: 107 تست PASS.
- PR #83: CI 109 تست/7 suite PASS؛ PR #84: CI 110 تست/7 suite PASS؛ PR #85 و #86 اسناد/ledger همگام و ادغام شدند.

## موارد باز
1. اجرای schedule event جدید پس از تغییر cron؛ باید run event=schedule و log/job PASS شود.
2. چند اجرای مستقل موفق Z.ai برای اثبات پایداری.
3. fault-injection فقط در محیط ایزوله؛ state تولیدی دستکاری نشود.
4. اثبات بارگذاری پنج سند در هر عامل خارجی؛ تا آن زمان compliance آن‌ها OPEN است.

## اقدام بعدی
CI تغییر cron را بررسی کن؛ پس از PASS، PR را ادغام و دست‌کم یک schedule event واقعی را از GitHub Actions تأیید کن. اگر schedule باز هم اجرا نشد، علت actor/platform را به‌عنوان مانع OPEN ثبت کن؛ T1/T3 و اتصال ابزارها شروع نشوند.
