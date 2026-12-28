# کار جاری Price_bot

## کار جاری
تکمیل Guard و Push محدود Pullfrog در شاخه `feat/guard-and-restricted-push`؛ سپس اثبات CI/Guard و ادغام امن PR.

## وضعیت
- مالک اجرای محدود و اصلاح دو سند مقدماتی را صریحاً مجاز کرده است.
- main مبنا: `e71eaaa86ca957316f6ceccb4c9ca760d0acc2b7`.
- مانع بودجه رفع مقدماتی: docs/PLAN.md از 4,915 به 3139 کاراکتر کاهش می‌یابد (حد 4,500).
- Pullfrog سه مرحله Groq، Nabeghe و Z.ai دارد؛ هدف این تغییر push=restricted در هر سه مرحله و حفظ shell=disabled است.
- auto chain فقط Groq→Nabeghe؛ Z.ai فقط با انتخاب دستی اجرا شود.
- Guard روی pull_request (opened/synchronize/reopened) باید PRهای با actor یا author برابر pullfrog[bot] را از تغییر فایل‌های محافظت‌شده منع کند.
- بدون Secret/credential/billing/permission access یا تغییر؛ بدون PAPER و معامله.

## اقدام بعدی
ساخت PR برای تغییرات Guard، Push محدود، Provider chain و مستندات؛ بررسی CI و Guard؛ ادغام فقط با همه چک‌ها سبز و diff محدود.

## معیار تکمیل
1. docs/PLAN.md حداکثر 4,500 کاراکتر.
2. Guard تغییر مسیرهای محافظت‌شده در PRهای Pullfrog را fail کند.
3. هر سه مرحله push=restricted و shell=disabled.
4. Z.ai از auto chain خارج و فقط دستی فعال باشد.
5. CI و Guard سبز، diff بازبینی‌شده، ادغام و read-back از main.
