# وضعیت جاری پروژه Price_bot

> آخرین به‌روزرسانی: 2026-12-28 (UTC)
> اعتبار: تا 2026-12-31؛ پس از آن مسیر بازیابی PROJECT_CONTROL.md و docs/PLAN.md اجرا شود.
> مرجع نهایی: PROJECT_CONTROL.md و PROJECT_PLAN.md.

## مأموریت
پژوهش و PAPER قابل ممیزی برای Aster، Hyperliquid، KuCoin و Wallex؛ هیچ معامله واقعی مجاز نیست؛ فقط PAPER. فقط سبد رژیم جاری فعال باشد.

## اولویت جاری مالک
تکمیل مدیر GitHub کم‌کدنویسی: اثبات بازبینی واقعی PR دارای کد، سپس ارزیابی Issue Triage و CI Fixer در Pullfrog. Hookdeck خارج از محدوده است.

## ضدفراموشی
- پیش از هر اقدام، پنج سند مرجع از یک snapshot خوانده و fingerprint شوند.
- ledger پیش/پس، شاخه مستقل، read-back و ثبت خطا/توقف الزامی است.
- انقضای STATE فقط از مسیر بازیابی مستند بخش 0 در PROJECT_CONTROL و A5 در docs/PLAN رفع می‌شود.

## مدیر و Pullfrog
- PR #139 با merge commit `81669d9676575b01539de24b5de1b28ffbc4dd82` و PR #140 با squash merge commit `391fd578ca72f8eea8c3334893e9fe5963fd5e80` ادغام شدند.
- Workflow اصلی: `.github/workflows/pullfrog.yml`; actor رسمی `pullfrog[bot]` اجرای خواندنی را dispatch می‌کند؛ اجرای دستی همچنان confirmation دقیق `RUN_READ_ONLY_TEST` می‌خواهد.
- حالت خودکار provider: Groq → Nabeghe → Z.ai؛ مدل Nabeghe برابر `nabeghe/free`. مالک رایگان‌بودن providerها را تأیید کرده است؛ هیچ Router یا fallback پولی مجاز نیست.
- اجرای Pullfrog روی PR #140: run #36، run ID `52269306033`, actor `pullfrog[bot]`, conclusion=success؛ check `pullfrog` سبز شد.
- Context builder پنج سند را با `PULLFROG_CONTEXT_READY` خواند؛ checkout=`81669d9676575b01539de24b5de1b28ffbc4dd82`.
- در run #36، Groq با HTTP 413 (حد 8,000 TPM؛ درخواست 13,530) شکست خورد؛ Nabeghe با `openai-compatible/nabeghe/free` موفق شد؛ Z.ai skipped شد. لاگ مصرف توکن را ثبت می‌کند؛ هیچ secret خوانده یا چاپ نشد.
- PR #140 مستنداتی/rename بود؛ خروجی run #36 وضعیت پروژه را بازگو کرد و بازبینی فنی diff کدنویسی را اثبات نمی‌کند. بازبینی یک PR دارای تغییر کد هنوز OPEN است.
- Push و shell همچنان disabled؛ contents:read؛ بدون schedule، Router، paid fallback، billing، auto-reload، approval یا auto-merge. هیچ تنظیم Console یا Fixer Mode تغییر نکرده است.
- سهمیه/هزینه باقیمانده از log به‌تنهایی قابل محاسبه نیست؛ مالک رایگان‌بودن Nabeghe و providerها را تأیید کرده است. در خطای 402/billing/credential یا quota exhaustion، توقف امن و بدون پرداخت الزامی است.

## نظارت GitHub و Hookdeck
- Hookdeck source `price-bot-ci` موجود است، اما subscription/connection/destination فعال نیست؛ اعلان خودکار هنوز راه‌اندازی نشده.
- مقصد اعلان یا subscription حدس زده نشود؛ Hookdeck فعلاً خارج از محدوده است.

## قواعد حیاتی
- PAPER ONLY؛ هیچ سفارش واقعی، برداشت، انتقال وجه یا تغییر مجوز حساب.
- هیچ secret/credential خوانده یا چاپ نشود.
- خرید، billing، اشتراک، کارت، auto-reload و fallback پولی ممنوع.
- CI سبز یا پیام آغازین bot به‌تنهایی اثبات بازبینی فنی کد نیست.

## فایل‌های اجباری برای مطالعه
1. PROJECT_CONTROL.md
2. PROJECT_PLAN.md
3. docs/STATE.md
4. docs/PLAN.md
5. docs/CURRENT_TASK.md
