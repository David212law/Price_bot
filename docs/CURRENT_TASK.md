# کار جاری Price_bot

## کار جاری
اعتبارسنجی اجرای واقعی Pullfrog پس از فعال‌سازی مسیر PR review خواندنی؛ Hookdeck فعلاً خارج از محدوده است.

## وضعیت
- PR #136 با squash در main ادغام شد؛ merge commit=e2905245808291681d01f328c37a8732eaf7f91d.
- GitHub App از قبل متصل است؛ مالک رایگان‌بودن providerهای Groq، Nabeghe و Z.ai را تأیید کرده است.
- Workflow اکنون actor رسمی pullfrog[bot] را برای job خواندنی می‌پذیرد؛ اجرای دستی همچنان confirmation دقیق RUN_READ_ONLY_TEST می‌خواهد.
- پیش‌فرض Nabeghe با مدل nabeghe/free است؛ Groq و Z.ai فقط انتخاب دستی.
- push و shell غیرفعال؛ contents:read؛ بدون schedule، Router، paid fallback، billing، auto-reload، approval و auto-merge.
- CI کنترل‌سنتر PR #136 موفق شد؛ run=51832556583. Pullfrog check مربوط به همان PR روی نسخه قدیمی main skipped شد و اجرای مدل واقعی هنوز اثبات نشده است.
- هیچ secret خوانده یا تغییر داده نشده؛ PAPER ONLY و بدون معامله.

## محدوده و ایمنی
- فقط PR review خواندنی و context پنج سند اجباری.
- در 429، 402، quota exhaustion، billing prompt یا credential error توقف امن؛ بدون retry یا fallback پولی.
- Hookdeck تا دستور بعدی مالک خارج از محدوده است.

## اقدام بعدی
اعتبارسنجی اولین PR جدید با Pullfrog؛ بررسی job، provider/model انتخاب‌شده و log برای موفقیت واقعی و نبود تغییر نوشتنی.

## معیار تکمیل
1. Pullfrog run از actor رسمی اجرا شود، نه skipped.
2. context پنج سند کامل و معتبر باشد.
3. مدل Nabeghe/nabeghe-free انتخاب شود.
4. job موفق و خروجی review ثبت شود؛ هیچ push/shell/write/billing انجام نشود.
