# وضعیت جاری پروژه Price_bot

> آخرین به‌روزرسانی: 2026-12-25 (UTC)
> اعتبار: تا 2026-12-29؛ پس از آن مسیر بازیابی PROJECT_CONTROL.md و docs/PLAN.md اجرا شود.
> مرجع نهایی: PROJECT_CONTROL.md و PROJECT_PLAN.md.

## مأموریت
پژوهش و PAPER قابل ممیزی برای Aster، Hyperliquid، KuCoin و Wallex؛ هیچ معامله واقعی مجاز نیست؛ فقط PAPER. فقط سبد رژیم جاری فعال باشد.

## اولویت جاری مالک
تکمیل امن Pullfrog به‌عنوان ابزار GitHub کم‌کدنویسی؛ سپس ارزیابی PR review و Issue triage و مدیر چندعاملی. فقط ابزار و سهمیه رایگان؛ بدون پرداخت.

## ضدفراموشی
- پیش از هر اقدام، پنج سند مرجع از یک snapshot خوانده و fingerprint شوند.
- ledger پیش/پس، شاخه مستقل، read-back و ثبت خطا/توقف الزامی است.
- انقضای STATE فقط از مسیر بازیابی مستند بخش 0 در PROJECT_CONTROL و A5 در docs/PLAN رفع می‌شود.

## مدیر و Pullfrog
- PR #117 و PR #122 به main ادغام شده‌اند؛ Workflow Pullfrog دستی و فقط با confirmation دقیق RUN_READ_ONLY_TEST اجرا می‌شود.
- Workflow در main: .github/workflows/pullfrog.yml؛ contents: read، push=disabled، shell=disabled؛ PR #130 اکنون همان مدل Groq موجود را نگه می‌دارد و prompt را برای کاهش احتمال عبور از 8K TPM فشرده می‌کند.
- PR #126 با commit=3986247c5e7b6c28d0c00722e5d1012a35f8f0d1 و PR #128 با commit=93a9963f086fb0c929f1faf8b3fa9155cb3ee5aa در 2026-12-25 squash شدند. PR #126 سقف fail-closed context را به 4,500 کاراکتر کاهش می‌دهد؛ PR #128 ورودی‌های prompt/name را به workflow_dispatch افزود.
- CI run 51779260732 روی head نهایی PR #126 موفق بود؛ این CI اجرای مدل یا سهمیه/هزینه provider را اثبات نمی‌کند.
- Pullfrog trial run 51050805318 شکست خورد؛ HTTP 413 برای 13,172 توکن در برابر سقف 8,000 TPM. اجرای موفق مدل هنوز اثبات نشده است.
- PR #121 باز/Draft و مستقل؛ PR #114 Groq باز و ناامن برای ادغام؛ PR #108 Qwen باز/Draft و تأییدنشده. Gemini حذف؛ Bale آرشیو و غیرفعال.
- لینک runهای Pullfrog برای PRهای #117، #119 و #123 از اتصال فعلی قابل دسترسی نیستند؛ هزینه/مصرف آن‌ها و سهمیه فعلی حساب نامعلوم است.
- CI نهایی PR #128 run=51818861160 موفق بود؛ شرط job فقط با confirmation یا prompt دقیقاً برابر RUN_READ_ONLY_TEST برقرار می‌شود.
- PR #130 مسیر Groq موجود را حفظ می‌کند: `groq/openai/gpt-oss-120b` + `GROQ_API_KEY`؛ context builder برای کاهش درخواست از سقف 8K TPM به حداکثر 1,800 کاراکتر فشرده شده است. این کاهش به‌تنهایی موفقیت provider را تضمین نمی‌کند.
- کد مدیر داخلی از قبل NABEGHE_API_KEY و ZHIPU_API_KEY را پشتیبانی می‌کرد؛ workflow قدیمی آرشیوی نام secret نابغه را NANBEIGE_API_KEY و Z.ai را ZHIPU_API_KEY نگاشت کرده بود. شاخه جدید همین نام‌های قدیمی را به named endpointهای Pullfrog متصل می‌کند؛ هیچ secret خوانده یا تغییر داده نشده است.
- Nabeghe endpoint از مدل nabeghe/free استفاده می‌کند که طبق مستند نابغه فقط توکن هدیهٔ همین گروه را مصرف می‌کند؛ وجود اعتبار هدیه در حساب هنوز تأیید نشده است. Z.ai endpoint به glm-4.7-flash وصل شده، اما رایگان‌بودن سهمیه حساب Z.ai اثبات نشده؛ تا تأیید هزینه هیچ dispatch/provider call انجام نشود.
- PR #132 با head=fec4e977ae39115307612b79c95df80911d1feb8 باز است؛ CI واحدها run=51828892507 موفق شد. check خودکار Pullfrog با run=51828896029 و job read-only=160232865085 با وضعیت skipped خاتمه یافت (superseded)؛ بنابراین اجرای agent/model یا مصرف توکن اثبات نشده است. هیچ اجرای مجددی انجام نشود تا هزینه و سهمیه رایگان روشن شود.
- PR #129 پس از ادغام #130 mergeable=false و عقب‌افتاده است؛ هنوز ادغام نشده و نیازمند تعیین تکلیف جداگانه است.

## قواعد حیاتی
- PAPER ONLY؛ هیچ سفارش واقعی، برداشت، انتقال وجه یا تغییر مجوز حساب.
- هیچ secret/credential خوانده یا چاپ نشود.
- خرید، billing، اشتراک، کارت، auto-reload و fallback پولی ممنوع؛ quota/rate limit/هزینه نامعلوم = توقف امن.
- code push، shell، approval، auto-merge و automationهای خودکار خاموش بمانند.
- CI سبز یا پیام آغازین bot به‌تنهایی اثبات اجرای موفق مدل یا review نیست.

## فایل‌های اجباری برای مطالعه
1. PROJECT_CONTROL.md
2. PROJECT_PLAN.md
3. docs/STATE.md
4. docs/PLAN.md
5. docs/CURRENT_TASK.md
