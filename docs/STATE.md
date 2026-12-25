# وضعیت جاری پروژه Price_bot

> آخرین به‌روزرسانی: 2026-12-26 (UTC)
> اعتبار: تا 2026-12-29؛ پس از آن مسیر بازیابی PROJECT_CONTROL.md و docs/PLAN.md اجرا شود.
> مرجع نهایی: PROJECT_CONTROL.md و PROJECT_PLAN.md.

## مأموریت
پژوهش و PAPER قابل ممیزی برای Aster، Hyperliquid، KuCoin و Wallex؛ هیچ معامله واقعی مجاز نیست؛ فقط PAPER. فقط سبد رژیم جاری فعال باشد.

## اولویت جاری مالک
فعال‌سازی Pullfrog برای PR review خواندنی و سپس Issue triage؛ مالک تأیید کرده GitHub App متصل و providerها رایگان‌اند. Hookdeck فعلاً خارج از محدوده است.

## ضدفراموشی
- پیش از هر اقدام، پنج سند مرجع از یک snapshot خوانده و fingerprint شوند.
- ledger پیش/پس، شاخه مستقل، read-back و ثبت خطا/توقف الزامی است.
- انقضای STATE فقط از مسیر بازیابی مستند بخش 0 در PROJECT_CONTROL و A5 در docs/PLAN رفع می‌شود.

## مدیر و Pullfrog
- PR #132 در 2026-12-25 با squash ادغام شد؛ merge commit: 7ebd4d5aecb00883ed2f411b721eaefea8720bb2.
- Workflow اصلی: .github/workflows/pullfrog.yml؛ workflow_dispatch؛ actor رسمی pullfrog[bot] مجاز به اجرای job خواندنی؛ اجرای دستی همچنان confirmation دقیق RUN_READ_ONLY_TEST؛ contents:read؛ push و shell غیرفعال؛ بدون schedule، Router، paid fallback یا auto-merge.
- provider پیش‌فرض Nabeghe با مدل nabeghe/free؛ Groq و Z.ai فقط انتخاب دستی. مالک رایگان‌بودن هر سه provider را تأیید کرده است. Secretها فقط map شده‌اند و هیچ مقدارشان خوانده یا تغییر داده نشده است.
- نام secretهای mapشده: GROQ_API_KEY، NANBEIGE_API_KEY و ZHIPU_API_KEY. هیچ مقدار secret خوانده، چاپ یا تغییر داده نشده است.
- اجرای واقعی مدل در Pullfrog run=51832703546 برای PR #137 موفق شد؛ log مدل `openai-compatible/nabeghe` را نشان می‌دهد و دو مرحله مصرف ثبت‌شده در مجموع 37,666 توکن دارند. این ثابت می‌کند inference انجام شده، اما نه موجودی هدیه، صفر بودن هزینه یا quota باقی‌مانده را.
- این اجرا بازبینی فنی کد را اثبات نمی‌کند: PR #137 فقط مستنداتی بود و عامل وضعیت working tree را بررسی کرد و `no_review_needed` گزارش داد؛ هنوز بازبینی یک PR دارای تغییر کد از سوی Pullfrog لازم است. هیچ push یا shell اجرا نشد؛ push/shell در تنظیمات disabled بود. در خطای quota، 429/402، billing یا credential، توقف امن و بدون fallback پولی.
- CI واحدهای PR #132 روی head نهایی پیش از ادغام موفق بود (run=51829465410). Pullfrog auto-check به علت superseded شدن skipped شد (run=51829467905)؛ اجرای مدل، inference، مصرف توکن یا هزینه اثبات نشده است.
- آزمایش قدیمی Pullfrog run=51050805318 با HTTP 413 شکست خورد: درخواست 13,172 توکن در برابر سقف 8,000 TPM؛ رفع قطعی این محدودیت با CI یا فشرده‌سازی prompt اثبات نشده است.
- PR #129 بسته و ادغام‌نشده است. PR #121 باز/Draft و مستقل؛ PR #114 Groq باز و ناامن برای ادغام؛ PR #108 Qwen باز/Draft و تأییدنشده. Gemini حذف؛ Bale آرشیو و غیرفعال.
- PR #136 با squash در 2026-12-25 ادغام شد؛ commit=e2905245808291681d01f328c37a8732eaf7f91d. فعال‌سازی شرط actor رسمی و پیش‌فرض Nabeghe در main ثبت شد.
- PR #137 با squash در 2026-12-26 ادغام شد؛ merge commit=cadd7de7e52c6bfcbfd1966f32bebe0835591f5f؛ CI نهایی run=51848448887 موفق. این PR وضعیت inference موفق run=51832703546 را ثبت کرد؛ بازبینی واقعی یک PR کدنویسی هنوز تأیید نشده است.

## نظارت GitHub و Hookdeck
- Hookdeck project=Event Gateway Starter؛ منبع GitHub به نام price-bot-ci موجود و exposed است.
- Event price-bot-ci.price_bot_repo_failure در دسترس است و subscriber باید head_branch=main و conclusion=failure را فیلتر کند؛ event اختصاصی main failure فعلاً available=false است.
- هیچ subscription، connection یا destination فعال/تعریف‌شده‌ای وجود ندارد؛ 20 درخواست اخیر به‌دلیل NO_CONNECTION رد شده‌اند. بنابراین اعلان/نظارت خودکار از Hookdeck هنوز فعال نیست.
- برای تکمیل، مقصد واقعی اعلان و روش subscription باید مشخص و تأیید شود؛ URL یا مقصد حدس زده نشود.

## قواعد حیاتی
- PAPER ONLY؛ هیچ سفارش واقعی، برداشت، انتقال وجه یا تغییر مجوز حساب.
- هیچ secret/credential خوانده یا چاپ نشود.
- خرید، billing، اشتراک، کارت، auto-reload و fallback پولی ممنوع.
- CI سبز یا پیام آغازین bot به‌تنهایی اثبات اجرای موفق مدل یا review نیست.

## فایل‌های اجباری برای مطالعه
1. PROJECT_CONTROL.md
2. PROJECT_PLAN.md
3. docs/STATE.md
4. docs/PLAN.md
5. docs/CURRENT_TASK.md
