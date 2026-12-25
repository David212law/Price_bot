# کار جاری Price_bot

## کار جاری
تکمیل و اعتبارسنجی اتصال چندارائه‌دهنده Pullfrog در PR شاخه مستقل؛ سپس آزمون read-only فقط با مسیر دارای سهمیه رایگان تأییدشده.

## وضعیت
- PR #129 بسته شده و ادغام نشده؛ PRهای #126، #128، #130 و #131 ادغام شده‌اند.
- Groq در workflow اصلی فعال و پیش‌فرض است: groq/openai/gpt-oss-120b با GROQ_API_KEY.
- کد مدیر داخلی از قبل Nabeghe و Z.ai را پشتیبانی می‌کرد؛ workflow آرشیوی قدیمی نام secret نابغه را NANBEIGE_API_KEY و Z.ai را ZHIPU_API_KEY ثبت کرده بود.
- شاخه feat/pullfrog-multi-provider-20261225 انتخاب دستی provider و named endpoints برای Nabeghe (nabeghe/free) و Z.ai (glm-4.7-flash) را اضافه می‌کند؛ secretها فقط با نامشان map شده‌اند و خوانده نشده‌اند.
- Nabeghe/free فقط از هدیه همان گروه استفاده می‌کند؛ موجودی هدیه حساب نامعلوم است. سهمیه رایگان Z.ai نیز تأیید نشده است.
- هیچ provider/API call یا Pullfrog dispatch انجام نشده؛ هیچ هزینه‌ای ایجاد/تأیید نشده است.

## محدوده و ایمنی
- فقط ابزار و سهمیه رایگان؛ توقف در quota، 429، 402، هزینه یا اعتبار نامعلوم.
- confirmation دقیق RUN_READ_ONLY_TEST حفظ شود؛ contents:read، push/shell disabled؛ بدون schedule، trigger خودکار، Router، paid fallback، کارت یا auto-reload.
- هیچ secret خوانده/چاپ/تغییر داده نشود؛ PAPER ONLY؛ هیچ معامله واقعی یا عملیات حساب صرافی.

## اقدام بعدی
اعتبارسنجی YAML و CI شاخه، بازخوانی workflow و اسناد؛ سپس PR. تا اثبات سهمیه رایگان، هیچ dispatch یا provider call انجام نشود.

## معیار تکمیل
1. CI و تست‌های workflow موفق.
2. سه provider در انتخاب دستی و نگاشت secretهای موجود ثبت شده باشند.
3. سهمیه/هزینه هر provider جداگانه روشن باشد؛ هیچ اجرای پولی یا fallback.
4. آزمون read-only فقط پس از اثبات هزینه صفر و با confirmation صریح انجام شود.
5. push، shell، approval و auto-merge همچنان خاموش بمانند.
