# کار جاری Price_bot

## کار جاری
تکمیل اعتبارسنجی بازبینی فنی Pullfrog برای یک PR دارای تغییر کد؛ اجرای جدید تا روشن‌شدن هزینه و سهمیه Nabeghe متوقف است. Hookdeck خارج از محدوده است.

## وضعیت
- PR #136 با squash در main ادغام شد؛ merge commit=e2905245808291681d01f328c37a8732eaf7f91d.
- GitHub App از قبل متصل است؛ مالک رایگان‌بودن providerهای Groq، Nabeghe و Z.ai را تأیید کرده است.
- Workflow اکنون actor رسمی pullfrog[bot] را برای job خواندنی می‌پذیرد؛ اجرای دستی همچنان confirmation دقیق RUN_READ_ONLY_TEST می‌خواهد.
- پیش‌فرض Nabeghe با مدل nabeghe/free است؛ Groq و Z.ai فقط انتخاب دستی.
- push و shell غیرفعال؛ contents:read؛ بدون schedule، Router، paid fallback، billing، auto-reload، approval و auto-merge.
- CI کنترل‌سنتر PR #136 موفق شد؛ run=51832556583. Pullfrog run=51832703546 روی PR #137 با conclusion=success و مدل `openai-compatible/nabeghe` اجرا شد؛ log مجموع 37,666 توکن مصرف‌شده را در دو مرحله ثبت می‌کند. این اجرا inference را ثابت می‌کند، نه رایگان‌بودن/موجودی سهمیه و نه کیفیت بازبینی کد؛ PR #137 مستنداتی بود و عامل `no_review_needed` گزارش کرد.
- هیچ secret خوانده یا تغییر داده نشده؛ PAPER ONLY و بدون معامله.

## محدوده و ایمنی
- فقط PR review خواندنی و context پنج سند اجباری.
- در 429، 402، quota exhaustion، billing prompt یا credential error توقف امن؛ بدون retry یا fallback پولی.
- Hookdeck تا دستور بعدی مالک خارج از محدوده است.

## اقدام بعدی
ابتدا هزینه و موجودی سهمیه Nabeghe را از منبع حساب تأییدپذیر مشخص کن؛ تا آن زمان هیچ dispatch یا provider call انجام نده.

## معیار تکمیل
1. اجرای مدل با job موفق و log قابل‌ممیزی: انجام شد (run=51832703546).
2. context پنج سند کامل و معتبر باشد: در log این run شواهد read-only context builder باید جداگانه بررسی شود.
3. provider: Nabeghe؛ quota/cost واقعی هنوز نامعلوم.
4. بازبینی فنی یک PR دارای تغییر کد با خروجی review معتبر هنوز انجام‌نشده؛ اجرای جدید به تأیید هزینه/سهمیه وابسته است.
5. هیچ push/shell/write/billing یا اقدام معاملاتی مجاز نیست.
