# کار جاری Price_bot

## کار جاری
اثبات بازبینی واقعی یک PR دارای تغییر کد توسط Pullfrog؛ PR #140 فقط مستنداتی بود و run #36 بازبینی فنی diff کد را ثابت نکرد.

## وضعیت
- PR #140 با squash ادغام شد؛ merge commit=`391fd578ca72f8eea8c3334893e9fe5963fd5e80`.
- Pullfrog run #36 (`52269306033`) روی PR #140 با conclusion=success و check سبز اجرا شد.
- Context builder پنج سند را کامل خواند و `PULLFROG_CONTEXT_READY` ثبت کرد.
- Groq با HTTP 413 (حد 8,000 TPM؛ درخواست 13,530) شکست خورد؛ fallback Nabeghe با مدل `nabeghe/free` موفق شد؛ Z.ai اجرا نشد.
- workflow حالت auto با زنجیره Groq → Nabeghe → Z.ai دارد؛ push و shell disabled، contents:read، بدون schedule، Router، paid fallback، approval و auto-merge.
- مالک رایگان‌بودن Groq، Nabeghe و Z.ai را تأیید کرده؛ هیچ secret خوانده یا تغییر داده نشد. هزینه/موجودی باقیمانده از log قابل تعیین نیست.
- PR #139 نیز با commit `81669d9676575b01539de24b5de1b28ffbc4dd82` ادغام شده است.
- هیچ کد معاملاتی، workflow، permission، credential یا تنظیم امنیتی در PR #140 تغییر نکرد.

## محدوده و ایمنی
- فقط PR review خواندنی و context پنج سند اجباری.
- در 429، 402، quota exhaustion، billing prompt یا credential error توقف امن؛ بدون مسیر پولی.
- Fix CI، Issue labeling، Push restricted و Shell همچنان فعال نشده‌اند؛ push/shell disabled باقی بمانند.
- Hookdeck خارج از محدوده؛ Bale آرشیو و غیرفعال؛ PAPER ONLY.

## اقدام بعدی
فهرست PRهای باز را بررسی و فقط یک PR دارای تغییر کدِ غیرمعاملاتی و کم‌ریسک را برای آزمون واقعی Review انتخاب کن؛ اگر مورد امنی وجود نداشت، کد تولیدی را صرفاً برای آزمون نساز.

## معیار تکمیل
1. اجرای Pullfrog واقعی و job موفق: انجام شد (run #36).
2. context پنج سند کامل: انجام شد (`PULLFROG_CONTEXT_READY`).
3. fallback Groq→Nabeghe: در run #36 مشاهده شد؛ Z.ai هنوز آزموده نشده.
4. بازبینی فنی یک PR دارای تغییر کد: OPEN.
5. Fix CI/Issue Triage و دسترسی Push: هنوز غیرفعال؛ نیازمند دسترسی Console و ارزیابی جداگانه.
6. هیچ secret، billing، PAPER یا معامله واقعی انجام نشد.
