# کار جاری Price_bot

## کار جاری
ارزیابی امن Pullfrog پس از ادغام اصلاح compact context؛ تا اثبات تناسب درخواست کامل با سهمیه رایگان Groq، هیچ اجرای جدید مدل انجام نشود.

## وضعیت
- PR #122 با squash در main ادغام شد: merge commit=`765fd660a5df16b58da2e7cb7110c7db150aacb9`.
- CI run `51054191931` روی head دقیق `954211d5c5d25ea804c2e2b05e8ff68e427c0d78` موفق شد؛ نصب وابستگی‌ها، compile control center، compile PAPER engine و unit tests همگی success.
- اسکریپت `scripts/pullfrog_context.py` پیش از مرحله Pullfrog هر پنج سند را کامل می‌خواند/اعتبارسنجی می‌کند، fingerprintها را ثبت می‌کند و excerptهای کامل منتخب را با سقف 14,000 کاراکتر می‌سازد؛ نقص/heading نامعتبر/عبور از سقف باعث توقف بدون truncate می‌شود.
- این کاهش context فقط prompt کنترل‌شده پروژه را محدود می‌کند؛ تضمین نمی‌کند درخواست داخلی کامل Pullfrog زیر سقف TPM ارائه‌دهنده بماند.
- آخرین اجرای Pullfrog، run `51050805318`، با HTTP 413 رد شد: درخواست 13,172 توکن در برابر حد 8,000 TPM. مدل وظیفه را انجام نداد؛ موفقیت review اثبات نشده است.
- پس از خطای TPM هیچ retry، provider call یا dispatch انجام نشده است. خرید/ارتقا/پرداخت پولی و paid fallback ممنوع است.
- PR #121 مستقل، Draft و ادغام‌نشده باقی می‌ماند؛ مجوز ادغام ندارد.
- تنظیمات Pullfrog (push/shell/approval/auto-merge و automationها) طبق اعلام مالک خاموش است؛ وضعیت Console از GitHub مستقلاً تأیید نشده است.

## محدوده و مجوز
- فقط سهمیه رایگان؛ بدون billing، خرید، اشتراک، کارت یا پرداخت خودکار؛ quota/rate limit یا هزینه نامعلوم = توقف.
- PAPER ONLY؛ معامله واقعی، سفارش، برداشت، انتقال وجه، تغییر حساب/permission و خواندن/چاپ secret ممنوع.
- Pullfrog manual-only بماند؛ push، shell، approval و auto-merge خاموش.
- ادغام PR #122 انجام شده؛ ادغام PRهای دیگر نیازمند مجوز جداگانه مالک است.

## اقدام بعدی
پیش از هر provider test جدید، مالک باید در داشبورد Groq Limits و Pullfrog Console امکان اجرای رایگان با سقف TPM موجود را بررسی کند. تا روشن‌شدن این موضوع و مجوز صریح جداگانه برای آزمون جدید، هیچ Pullfrog dispatch یا provider call انجام نشود.

## معیار تکمیل
فقط اجرای واقعی با log قابل‌بررسی که پنج سند را رعایت کند، درخواست را در quota رایگان نگه دارد، read-only بماند و گزارش review قابل‌ردیابی تولید کند؛ CI سبز یا پیام آغاز bot به‌تنهایی کافی نیست.
