# کار جاری Price_bot

## کار جاری
تکمیل همگام‌سازی اسناد ضدفراموشی پس از ادغام PR #126 و سپس ارزیابی امن اجرای واقعی Pullfrog.

## وضعیت
- PR #126 با squash merge commit=3986247c5e7b6c28d0c00722e5d1012a35f8f0d1 در main ادغام شد.
- نسخه main اکنون context builder با سقف fail-closed برابر 4,500 کاراکتر دارد؛ پنج سند کامل محلی خوانده و اعتبارسنجی می‌شوند و فقط brief منتخب و fingerprintها به مدل ارسال می‌شوند.
- CI run 51779260732 روی head نهایی PR #126 موفق بود؛ این نتیجه اجرای مدل را اثبات نمی‌کند.
- PR #125 پس از ادغام #126 با main diverged شد و mergeable=false؛ مقایسه نشان داد شاخه آن 34 commit جلو و 1 commit عقب است. تداخل action_ledger نیازمند بازپایه‌گذاری امن است.
- Pullfrog trial run 51050805318 شکست خورد: HTTP 413 برای درخواست 13,172 توکن در برابر سقف 8,000 TPM.
- هزینه/مصرف سه run قدیمی Pullfrog و سهمیه فعلی Groq از اتصال فعلی قابل تأیید نیست؛ بدون Usage/Limits یا شواهد معتبر provider هیچ درخواست آزمایشی ارسال نشود.
- code push، shell، approval، auto-merge و automationهای خودکار خاموش بمانند؛ هیچ secret خوانده/چاپ نشود.

## محدوده و ایمنی
- مستندسازی، شاخه مستقل، PR و CI غیرعملیاتی در محدوده مجاز است.
- فقط ابزار/سهمیه رایگان؛ بدون billing، کارت، اشتراک، Router، auto-reload یا paid fallback.
- در quota/rate limit/429/هزینه نامعلوم/نیاز billing توقف فوری.
- PAPER ONLY؛ هیچ معامله واقعی، سفارش، برداشت، انتقال وجه یا تغییر حساب/permission.

## اقدام بعدی
پس از ادغام اسناد همگام‌شده در main، فقط مسیرهای معتبر برای مشاهده سهمیه و هزینه را بررسی کن؛ تا رفع ابهام هیچ Pullfrog dispatch یا provider call انجام نشود.

## معیار تکمیل
1. اسناد ضدفراموشی با وضعیت واقعی PRها و Pullfrog همگام و CI روی head نهایی موفق باشد.
2. اجرای Pullfrog read-only روی پنج سند و ثبت fingerprintها، بدون تغییر فایل/PR/نظر/label.
3. اثبات مدل انتخابی، مصرف توکن و هزینه صفر/درون سهمیه رایگان.
4. توقف امن در quota/rate-limit و عدم retry/paid fallback.
5. پس از PASS مستقل، ارزیابی جداگانه PR review و Issue triage؛ push/shell/approval/auto-merge همچنان خاموش.
