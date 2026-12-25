# کار جاری Price_bot

## کار جاری
حفظ Groq موجود و فشرده‌سازی prompt برای کاهش احتمال خطای 413؛ سپس بررسی CI و سهمیه قبل از آزمون read-only.

## وضعیت
- PR #126 با commit=3986247c5e7b6c28d0c00722e5d1012a35f8f0d1 و PR #128 با commit=93a9963f086fb0c929f1faf8b3fa9155cb3ee5aa در main ادغام شدند.
- نسخه main اکنون context builder با سقف fail-closed برابر 4,500 کاراکتر دارد؛ پنج سند کامل محلی خوانده و اعتبارسنجی می‌شوند و فقط brief منتخب و fingerprintها به مدل ارسال می‌شوند. PR #130 همان Groq موجود را نگه می‌دارد و prompt را تا سقف 1,800 کاراکتر محدود می‌کند. اجرای Workflow فقط با confirmation یا prompt دقیقاً برابر RUN_READ_ONLY_TEST ممکن است.
- CI run 51779260732 روی head نهایی PR #126 و CI run 51818861160 روی head نهایی PR #128 موفق بودند؛ این نتایج اجرای مدل را اثبات نمی‌کنند.
- PR #125 پس از ادغام #126 با main diverged شد؛ تغییرات مستنداتی آن از شاخه جدید PR #127 بازپایه‌گذاری و ادغام شد.
- Pullfrog trial run 51050805318 شکست خورد: HTTP 413 برای درخواست 13,172 توکن در برابر سقف 8,000 TPM.
- هزینه/مصرف سه run قدیمی Pullfrog و سهمیه فعلی Groq از اتصال فعلی قابل تأیید نیست؛ بدون Usage/Limits یا شواهد معتبر provider هیچ درخواست آزمایشی ارسال نشود.
- code push، shell، approval، auto-merge و automationهای خودکار خاموش بمانند؛ هیچ secret خوانده/چاپ نشود.

## محدوده و ایمنی
- مستندسازی، شاخه مستقل، PR و CI غیرعملیاتی در محدوده مجاز است.
- فقط ابزار/سهمیه رایگان؛ بدون billing، کارت، اشتراک، Router، auto-reload یا paid fallback.
- در quota/rate limit/429/هزینه نامعلوم/نیاز billing توقف فوری.
- PAPER ONLY؛ هیچ معامله واقعی، سفارش، برداشت، انتقال وجه یا تغییر حساب/permission.

## اقدام بعدی
پس از CI، ابتدا سهمیه واقعی Groq و وضعیت هزینه runهای قبلی باید تأیید شود؛ تا آن زمان هیچ dispatch/provider call انجام نشود. secret موجود GROQ_API_KEY تغییر داده یا خوانده نمی‌شود.

## معیار تکمیل
1. اسناد ضدفراموشی با وضعیت واقعی PRها و Pullfrog همگام و CI روی head نهایی موفق باشد.
2. اجرای Pullfrog read-only روی پنج سند و ثبت fingerprintها، بدون تغییر فایل/PR/نظر/label.
3. اثبات مدل انتخابی، مصرف توکن و هزینه صفر/درون سهمیه رایگان.
4. توقف امن در quota/rate-limit و عدم retry/paid fallback.
5. پس از PASS مستقل، ارزیابی جداگانه PR review و Issue triage؛ push/shell/approval/auto-merge همچنان خاموش.
