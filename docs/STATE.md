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
- PR #117 به main ادغام شده؛ Workflow دستی و فقط با confirmation دقیق RUN_READ_ONLY_TEST اجرا می‌شود.
- Workflow در main: .github/workflows/pullfrog.yml؛ contents: read، push=disabled، shell=disabled؛ مدل pin شده groq/openai/gpt-oss-120b.
- نسخه موجود در main سقف محلی 14,000 کاراکتر دارد. PR #126 (باز/Draft، head=6c524e2d76b49a4543e9513e4c7c35515d0d6b66؛ CI run 51779162015 موفق، شامل آزمون prompt واقعی) پیشنهاد کاهش سقف به 4,500 کاراکتر را می‌دهد؛ این تغییر تا ادغام PR در main اعمال‌شده محسوب نمی‌شود.
- PR #122 با merge commit 765fd660a5df16b58da2e7cb7110c7db150aacb9 به main ادغام شده؛ تست context و CI موفق بوده‌اند. PR #123 تست fingerprint هر پنج سند را در شاخه PR #122 تکمیل کرده و از طریق PR #122 به main رسیده است.
- Pullfrog trial run 51050805318 شکست خورد؛ job read-only در مرحله اجرای Pullfrog failure است. گزارش قبلی خطای HTTP 413 را برای درخواست 13,172 توکن در برابر سقف 8,000 TPM ثبت کرده است.
- PR #121 باز، Draft و ادغام‌نشده است؛ head=2ab2ad5757fb5ec6e475d03aa5447d79cbcb1ac3. این PR صرفاً ثبت قدیمی merge PR #120 است و وضعیت main را تعیین نمی‌کند.
- PR #114 Groq باز و ناامن برای ادغام است؛ PR #108 Qwen باز/Draft و تأییدنشده است. Gemini حذف؛ Bale آرشیو و غیرفعال.
- Pullfrog لینک runهای PR #117، #119 و #123 از ابزارهای موجود قابل دسترسی نیستند؛ نتیجه مدل، مصرف و هزینه آن‌ها نامعلوم است. ممیزی 2026-12-25 نشان داد بدون دسترسی به Usage/Limits یا ارسال درخواست API، سهمیه باقی‌مانده قابل اثبات نیست؛ هیچ درخواست API برای جلوگیری از هزینه نامعلوم ارسال نشد.
- PR #125 (باز/Draft؛ head=6ee57a27c913ce1fda4ed140091e0c3ec983ce05؛ CI run 51779047862 موفق) وضعیت اسناد را همگام می‌کند؛ PR #126 (باز/Draft؛ head=6c524e2d76b49a4543e9513e4c7c35515d0d6b66؛ CI run 51779162015 موفق) بودجه prompt را اصلاح می‌کند. هیچ‌کدام merge نشده‌اند؛ CI موفق، اجرای مدل را اثبات نمی‌کند.
- code push، shell، approval، auto-merge و automationهای خودکار خاموش بمانند؛ read-only موفق هنوز اثبات نشده است. هزینه runهای قبلی و quota فعلی Groq نامعلوم‌اند.

## قواعد حیاتی
- PAPER ONLY؛ هیچ سفارش واقعی، برداشت، انتقال وجه یا تغییر مجوز حساب.
- هیچ secret/credential خوانده یا چاپ نشود.
- خرید، billing، اشتراک، کارت، auto-reload و fallback پولی ممنوع؛ quota/rate limit/هزینه نامعلوم = توقف امن.
- CI سبز یا پیام آغازین bot به‌تنهایی اثبات اجرای موفق مدل یا review نیست.

## فایل‌های اجباری برای مطالعه
PROJECT_CONTROL.md؛ PROJECT_PLAN.md؛ docs/STATE.md؛ docs/PLAN.md؛ docs/CURRENT_TASK.md.
