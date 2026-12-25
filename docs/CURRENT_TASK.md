# کار جاری Price_bot

## کار جاری
تکمیل آزمون امن Pullfrog read-only پس از اصلاح compact context؛ ابتدا رفع مانع مشاهده‌پذیری مصرف/هزینه و سهمیه رایگان.

## وضعیت تأییدشده
- ممیزی 2026-12-25: راه مستقلِ بدون Groq Console و بدون درخواست API برای خواندن سهمیه باقی‌مانده پیدا نشد؛ سقف‌های عمومی جایگزین سهمیه حساب نیستند. هیچ درخواست provider/API برای سنجش سهمیه ارسال نشد.
- PR #125 باز/Draft، head=6ee57a27c913ce1fda4ed140091e0c3ec983ce05؛ CI run 51779047862 completed/success روی همین head. PR #126 باز/Draft، head=6c524e2d76b49a4543e9513e4c7c35515d0d6b66؛ CI run 51779162015 completed/success روی همین head؛ آزمون اسناد واقعی و سقف prompt نیز موفق شد. هر دو هنوز merge نشده‌اند؛ CI فقط تست/کامپایل است و اجرای Pullfrog را ثابت نمی‌کند.
- PR #122 به main ادغام شده است؛ merge commit=765fd660a5df16b58da2e7cb7110c7db150aacb9. اصلاح context builder، Workflow دستی و تست‌های آن در main هستند.
- PR #123 فقط به شاخه PR #122 ادغام شد و تست Fingerprint هر پنج سند را تقویت کرد؛ این تغییر همراه PR #122 به main رسیده است.
- CI روی کد اصلاح‌شده موفق بوده؛ این موفقیت فقط تست/کامپایل است و اجرای Pullfrog یا Groq را ثابت نمی‌کند.
- Pullfrog read-only trial run 51050805318 شکست خورد؛ گزارش خطای HTTP 413: 13,172 tokens در برابر 8,000 TPM. پس از اصلاح compact context هنوز اجرای واقعی موفق اثبات نشده است.
- PR #121 باز و Draft است و head آن 2ab2ad5757fb5ec6e475d03aa5447d79cbcb1ac3؛ PR #114 باز و ناامن برای ادغام؛ PR #108 باز/Draft و Qwen تأییدنشده.
- لینک‌های Pullfrog workflow-run برای PR #117، #119 و #123 از اتصال فعلی قابل دسترسی نیستند؛ مدل، token usage، هزینه و نتیجه آن‌ها نامعلوم است.
- سهمیه فعلی Groq و تنظیمات فعلی Pullfrog Console مستقلاً قابل خواندن نیستند؛ تأییدهای قبلی مالک صرفاً گزارش مالک هستند.

## محدوده و ایمنی
- اختیار مستمر مالک برای مستندسازی، شاخه/PR و CI غیرعملیاتی برقرار است؛ این سند مجوز merge به main یا اجرای provider با هزینه/سهمیه نامعلوم نیست.
- فقط Groq Free یا ابزار رایگان با سهمیه قطعی؛ بدون billing، کارت، اشتراک، Router، auto-reload، paid fallback یا retry پرهزینه.
- در quota/rate limit/429/هزینه نامعلوم/نیاز billing توقف فوری؛ هیچ secret خوانده یا چاپ نشود.
- Pullfrog: push=disabled، shell=disabled، approval=false، auto-merge=false؛ automationهای خودکار خاموش.
- PAPER ONLY؛ هیچ معامله واقعی، سفارش، برداشت، انتقال وجه یا تغییر حساب/permission.

## اقدام بعدی
رفع مانع مشاهده‌پذیری: فقط شواهدی که هزینه اجرای قبلی و سهمیه فعلی Groq را بدون ابهام نشان دهند قابل قبول‌اند. از اتصال فعلی راه مستقلِ بدون Console یا درخواست API وجود ندارد. تا وقتی این دو مورد روشن نشده‌اند، هیچ dispatch یا provider call انجام نشود. پس از اثبات رایگان‌بودن، یک آزمون دستی read-only با confirmation دقیق RUN_READ_ONLY_TEST اجرا و log کامل بررسی شود.

## معیار تکمیل
1. اجرای Pullfrog read-only روی پنج سند و ثبت fingerprintها، بدون تغییر فایل/PR/نظر/label.
2. اثبات مدل انتخابی، مصرف توکن و هزینه صفر/درون سهمیه رایگان.
3. توقف امن در quota/rate-limit و عدم retry/paid fallback.
4. پس از PASS مستقل، ارزیابی جداگانه PR review و Issue triage؛ push/shell/approval/auto-merge همچنان خاموش.
