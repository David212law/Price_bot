# وضعیت جاری پروژه Price_bot

> آخرین به‌روزرسانی: 2026-12-22 (UTC)
> اعتبار: تا 2026-12-29؛ پس از آن مسیر بازیابی مالک در PROJECT_CONTROL.md و docs/PLAN.md اجرا شود.
> مرجع نهایی: PROJECT_CONTROL.md و PROJECT_PLAN.md.

## مأموریت
پژوهش و PAPER قابل ممیزی، ابزارمحور و کم‌کد برای Aster، Hyperliquid، KuCoin و Wallex؛ هیچ معامله واقعی مجاز نیست. فقط سبد رژیم جاری فعال باشد.

## اولویت جاری مالک
تکمیل مدیر خودکار کم‌کدنویسی GitHub و ارزیابی امن Pullfrog؛ ابزارهای آماده/GitHub-native و سهمیه رایگان، بدون پرداخت خودکار.

## ضدفراموشی
- پنج سند مرجع از شاخه هدف خوانده و fingerprint شوند؛ حافظه گفتگو مرجع وضعیت نیست.
- انقضای STATE با مجوز صریح مالک فقط از مسیر بازیابی مستند در PROJECT_CONTROL بخش 0 و docs/PLAN.md بخش A5 رفع می‌شود.
- ledger پیش/پس، شاخه مستقل، read-back و fingerprint نهایی الزامی است.

## مدیر و ابزارها
- PR #117 در 2026-12-22 به main ادغام شد؛ merge commit=139c42cdf05346c0d26c290024a6581962000df6.
- Pullfrog manual-only است؛ مدل Groq Free انتخاب شده، push و shell در workflow خاموش‌اند. مالک اعلام کرده approval، auto-merge و automationها نیز در Console خاموش‌اند؛ این تنظیمات از GitHub مستقل تأیید نشده‌اند.
- Pullfrog read-only trial run 51050805318 پیش از انجام وظیفه با HTTP 413 رد شد: 13,172 توکن درخواست در برابر سقف 8,000 TPM. هیچ review موفقی اثبات نشده و هیچ retry/provider call پس از آن انجام نشده است.
- PR #122 با squash در main ادغام شد؛ merge commit=765fd660a5df16b58da2e7cb7110c7db150aacb9. CI run 51054191931 روی head دقیق 954211d5c5d25ea804c2e2b05e8ff68e427c0d78 موفق شد.
- PR #122 ابزار scripts/pullfrog_context.py را اضافه می‌کند: هر پنج سند کامل خوانده/اعتبارسنجی می‌شوند، fingerprint ثبت می‌شود، excerptهای کامل و منتخب با سقف 14,000 کاراکتر تولید می‌شوند و در نقص/عبور از سقف fail-closed می‌شود. این سقف محلی، تناسب کل درخواست داخلی Pullfrog با TPM را تضمین نمی‌کند.
- PR #121 همچنان Draft و ادغام‌نشده است؛ مستقل از PR #122 و فاقد مجوز ادغام.
- PR #114 (Groq legacy) و PR #108 (Qwen آزمایشی) ادغام نشده‌اند؛ Gemini CLI از برنامه حذف شده است.
- ChatGPT Automation مدیر اجرایی ساده PAUSED است؛ Hookdeck subscription زنده و اعلان روزانه فعال اثبات نشده‌اند.

## قواعد حیاتی
- PAPER ONLY؛ هیچ سفارش واقعی، برداشت، انتقال وجه یا تغییر مجوز حساب.
- بدون خرید، billing، اشتراک، کارت یا پرداخت خودکار؛ پایان quota/rate limit یا هزینه نامعلوم = توقف امن.
- Secret/credential هرگز خوانده یا چاپ نشود.
- Pullfrog فقط دستی؛ push، shell، approval و auto-merge خاموش بمانند.
- CI موفق، به‌تنهایی اثبات موفقیت عملیاتی Pullfrog یا انجام review نیست.

## فایل‌های اجباری برای مطالعه
1. PROJECT_CONTROL.md
2. PROJECT_PLAN.md
3. docs/STATE.md
4. docs/PLAN.md
5. docs/CURRENT_TASK.md
