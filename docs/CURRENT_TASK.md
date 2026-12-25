# کار جاری Price_bot

## کار جاری
تکمیل مسیر اعلان خطاهای GitHub Actions از Hookdeck، پس از تعیین مقصد دریافت اعلان و تأیید تغییرات لازم.

## وضعیت
- PR #132 در 2026-12-25 با squash به main ادغام شد؛ merge commit=7ebd4d5aecb00883ed2f411b721eaefea8720bb2.
- PR #133 همگام‌سازی اسناد را با squash ادغام کرد؛ merge commit=87dba56c4572ade5b63fb4a19018fb00e9fde282.
- Pullfrog workflow در main فعال و فقط دستی است؛ confirmation دقیق RUN_READ_ONLY_TEST، contents:read، push/shell disabled و بدون schedule یا auto-merge.
- انتخاب provider: Groq پیش‌فرض؛ Nabeghe با nabeghe/free؛ Z.ai با glm-4.7-flash. Secret names map شده‌اند اما مقدار/وجود/اعتبارشان بررسی نشده و نباید خوانده شوند.
- CI واحدهای PR #132 روی head نهایی موفق بود (run=51829465410). Pullfrog check skipped/superseded بود (run=51829467905)؛ اجرای مدل/provider اثبات نشده است.
- هزینه/مصرف تاریخی Pullfrog و سهمیه جاری Groq، Nabeghe و Z.ai نامعلوم است؛ هیچ dispatch یا provider call تا اثبات رایگان‌بودن مجاز نیست.
- Hookdeck project=Event Gateway Starter؛ source price-bot-ci موجود و exposed است. Event price-bot-ci.price_bot_repo_failure در دسترس است و فیلتر branch=main باید سمت subscriber اعمال شود.
- Hookdeck هیچ subscription، connection یا destination ندارد؛ 20 درخواست اخیر به‌علت NO_CONNECTION رد شده‌اند. Event اختصاصی main failure فعلاً available=false است؛ بنابراین اعلان خودکار فعال نیست.
- در 100 اجرای اخیر GitHub Actions، failure شاخه main مشاهده‌شده فقط run=51050805318 (HTTP 413 قدیمی و از قبل ثبت‌شده) بود؛ failure جدیدی پیدا نشد.

## محدوده و ایمنی
- فقط بررسی GET و مستندسازی؛ هر تغییر Hookdeck باید پس از تعیین مقصد و تأیید مشخص انجام شود.
- هیچ secret read/write، dispatch، provider/API call، billing، Router، PAPER یا معامله.
- فقط سهمیه رایگان؛ توقف در quota، 429، 402، هزینه یا اعتبار نامعلوم.
- confirmation دقیق RUN_READ_ONLY_TEST حفظ شود؛ contents:read، push/shell disabled؛ بدون schedule، trigger خودکار، Router، paid fallback، کارت یا auto-reload.

## اقدام بعدی
اقدام بعدی: تعیین مقصد مشخص دریافت اعلان‌های شکست (مثلاً webhook endpoint متعلق به سرویس موردنظر) و اخذ تأیید برای ایجاد/اتصال آن در Hookdeck.

## معیار تکمیل
1. GitHub source در Hookdeck موجود و exposed است.
2. event مناسب شکست workflow در دسترس است و subscriber فیلتر دقیق main/failure دارد.
3. destination و connection فعال و آزمایش‌شده‌اند؛ subscription یا receiver دریافت را تأیید می‌کند.
4. سهمیه و هزینه هر provider مستقل و بدون دسترسی به secret اثبات شده است.
5. تا اثبات رایگان‌بودن، هیچ Pullfrog dispatch یا provider call انجام نشود.
