# کار جاری Price_bot

## کار جاری
تعیین تکلیف PR #129 و رفع مانع مشاهده‌پذیری هزینه اجراهای قبلی و سهمیه جاری Groq؛ سپس ارزیابی امن آزمون Pullfrog read-only.

## وضعیت
- PR #130 با تأیید صریح مالک در 2026-12-25 با squash merge commit=7dacddae8ae16543f882342bf3b5af8e6f530a76 ادغام شد.
- CI نهایی PR #130 روی head=edd899cfa5fecbdb7a6ccde04b807fc753e3f392 موفق بود؛ run=51820832207.
- Groq (groq/openai/gpt-oss-120b) و secret reference موجود GROQ_API_KEY حفظ شدند؛ context prompt به 1,800 کاراکتر محدود شد.
- PR #129 باز اما mergeable=false و عقب‌افتاده است؛ ادغام نشده.
- Pullfrog trial run 51050805318 پیش‌تر با HTTP 413 شکست خورد: 13,172 توکن در برابر سقف 8,000 TPM.
- هزینه/مصرف اجراهای قبلی و سهمیه واقعی فعلی Groq نامعلوم است؛ هیچ dispatch یا provider call انجام نشود تا ابهام برطرف شود.
- هیچ secret خوانده یا چاپ نشود؛ billing، خرید، Router، paid fallback، auto-reload و PAPER/معامله واقعی ممنوع.

## محدوده و ایمنی
- مستندسازی، شاخه مستقل، PR و CI غیرعملیاتی در محدوده مجاز است.
- فقط ابزار/سهمیه رایگان؛ در quota/rate limit/429/هزینه نامعلوم/نیاز billing توقف فوری.
- PAPER ONLY؛ هیچ معامله واقعی، سفارش، برداشت، انتقال وجه یا تغییر حساب/permission.

## اقدام بعدی
بررسی مسیر معتبر و بدون هزینه برای تعیین هزینه تاریخی Pullfrog و quota جاری Groq؛ همچنین تعیین تکلیف PR #129. تا آن زمان هیچ provider/API call یا Pullfrog dispatch انجام نشود.

## معیار تکمیل
1. اسناد ضدفراموشی با وضعیت واقعی PRها و Pullfrog همگام و CI روی head نهایی موفق باشد.
2. اجرای Pullfrog read-only روی پنج سند و ثبت fingerprintها، بدون تغییر فایل/PR/نظر/label.
3. اثبات مدل انتخابی، مصرف توکن و هزینه صفر/درون سهمیه رایگان.
4. توقف امن در quota/rate-limit و عدم retry/paid fallback.
5. پس از PASS مستقل، ارزیابی جداگانه PR review و Issue triage؛ push/shell/approval/auto-merge همچنان خاموش.
