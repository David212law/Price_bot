# کار جاری Price_bot

## کار جاری
اصلاح مسیر Prompt منشن Pullfrog در هر سه provider، ثبت دقیق تفاوت شواهد run #67 و run لغوشده PR #153، سپس بررسی CI و تکمیل تست کنترل‌شده Issue #149.

## وضعیت
- مبنای main: 461ed4a65af011823e95311cfda2fd26b650af6c؛ PR #153 ادغام شده است.
- Groq primary با مدل groq/compound؛ Z.ai fallback با glm-4.7-flash؛ Nabeghe فقط دستی.
- گزارش مالک از Pullfrog run #67: موفق در 4m44s، 559,532 توکن؛ کشف ناسازگاری مرتبط با T1. کامنت GitHub PR #153 جداگانه run 52610240847 را cancelled ثبت می‌کند.
- Issue #149 دارای منشن قبلی است؛ run 52359489668 در Final gate شکست خورد و برچسب‌گذاری انجام نشد/اثبات نشده است.
- کد فعلی validator فقط marker متنی T1 را می‌سنجد و docs/PLAN.md آن را دارد؛ heading مستقل ## T1 بدون log خطای دقیق اضافه نشود.
- هیچ secret، credential، billing، معامله واقعی یا PAPER مجاز نیست.

## محدوده و ایمنی
- فقط شاخه مستقل، تغییر محدود workflow/docs، PR و CI؛ بدون force push یا بازنویسی تاریخچه.
- shell همواره disabled؛ push فقط restricted.
- Groq primary، Z.ai fallback، Nabeghe manual only؛ هیچ Router یا fallback پولی.
- بدون secret read/write، permission/ruleset change، bypass یا دست‌کاری billing.

## اقدام بعدی
پس از ثبت پیشینی و fingerprintهای پنج سند، در هر سه provider عبارت ورودی Prompt را به inputs.prompt مشروط کن؛ سپس اسناد و ledger را به‌روزرسانی، read-back و CI را بررسی کن. پس از merge مجاز، منشن آزمایشی Issue #149 را اجرا و نتیجه واقعی label را ثبت کن.

## معیار تکمیل
1. هر سه provider ورودی Prompt را از inputs.prompt می‌گیرند، به‌جز RUN_READ_ONLY_TEST/خالی.
2. پنج سند از snapshot واحد همگام و در بودجه باشند.
3. validator واقعی و تمام CI checks موفق باشند.
4. Guard سبز و shell disabled/push restricted حفظ شوند.
5. آزمون Issue #149 واقعاً label ایجاد کند؛ صرف پاسخ bot کافی نیست.
