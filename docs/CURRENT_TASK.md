# کار جاری Price_bot

## کار جاری
راستی‌آزمایی read-only تنظیمات حساب Pullfrog و شواهد سهمیه/هزینه؛ بدون اجرای مدل تا اثبات رایگان‌بودن.

## وضعیت
- PR #132 اتصال انتخاب دستی Groq/Nabeghe/Z.ai را در 2026-12-25 با squash به main ادغام کرد؛ merge commit=7ebd4d5aecb00883ed2f411b721eaefea8720bb2.
- Workflow اصلی در .github/workflows/pullfrog.yml فقط دستی است؛ confirmation دقیق RUN_READ_ONLY_TEST، contents:read، push/shell disabled و بدون schedule یا auto-merge.
- انتخاب provider: Groq پیش‌فرض؛ Nabeghe با nabeghe/free؛ Z.ai با glm-4.7-flash. Secret names map شده‌اند اما مقدار/وجود/اعتبارشان بررسی نشده و نباید خوانده شوند.
- CI واحدهای PR #132 روی head نهایی موفق بود (run=51829465410). Pullfrog check skipped/superseded بود (run=51829467905)؛ اجرای مدل/provider اثبات نشده است.
- هزینه/مصرف تاریخی Pullfrog و سهمیه جاری Groq، Nabeghe و Z.ai نامعلوم است. Nabeghe gift-token pool فقط در صورت داشتن موجودی قابل استفاده است؛ Z.ai رایگان‌بودنش اثبات نشده.
- آزمایش قدیمی Pullfrog run=51050805318 با HTTP 413 (13,172 tokens در برابر 8,000 TPM) شکست خورد.

## محدوده و ایمنی
- فقط بررسی GET و تنظیمات قابل مشاهده؛ هیچ secret read/write، dispatch، provider/API call، billing، Router، PAPER یا معامله.
- فقط سهمیه رایگان؛ توقف در quota، 429، 402، هزینه یا اعتبار نامعلوم.
- confirmation دقیق RUN_READ_ONLY_TEST حفظ شود؛ contents:read، push/shell disabled؛ بدون schedule، trigger خودکار، Router، paid fallback، کارت یا auto-reload.

## اقدام بعدی
اقدام بعدی: بررسی read-only وضعیت Pullfrog App/Hookdeck و runهای Actions، بدون اجرای مدل یا تغییر تنظیمات.

## معیار تکمیل
1. PR #132 در main ادغام شده و commit آن ثبت شده است.
2. workflow چندارائه‌دهنده در main موجود و محدودیت‌های read-only حفظ شده‌اند.
3. CI موفق است، اما اجرای مدل و هزینه/توکن اثبات نشده است.
4. سهمیه و هزینه هر provider باید مستقل و بدون دسترسی به secret اثبات شود.
5. تا اثبات رایگان‌بودن، هیچ dispatch یا provider call انجام نشود.
