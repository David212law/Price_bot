# کار جاری Price_bot

## کار جاری
تعیین تکلیف PR #132 اتصال چندارائه‌دهنده Pullfrog؛ پس از ادغام مجاز و اثبات سهمیه رایگان، اجرای read-only کنترل‌شده.

## وضعیت
- PR #129 بسته شده و ادغام نشده؛ PRهای #126، #128، #130 و #131 ادغام شده‌اند.
- Groq در workflow اصلی فعال و پیش‌فرض است: groq/openai/gpt-oss-120b با GROQ_API_KEY.
- کد مدیر داخلی از قبل Nabeghe و Z.ai را پشتیبانی می‌کرد؛ workflow آرشیوی قدیمی نام secret نابغه را NANBEIGE_API_KEY و Z.ai را ZHIPU_API_KEY ثبت کرده بود.
- شاخه feat/pullfrog-multi-provider-20261225 انتخاب دستی provider و named endpoints برای Nabeghe (nabeghe/free) و Z.ai (glm-4.7-flash) را اضافه می‌کند؛ secretها فقط با نامشان map شده‌اند و خوانده نشده‌اند.
- Nabeghe/free فقط از هدیه همان گروه استفاده می‌کند؛ موجودی هدیه حساب نامعلوم است. سهمیه رایگان Z.ai نیز تأیید نشده است.
- CI واحدها روی PR #132 موفق است (run=51828892507). check خودکار Pullfrog به run=51828896029 رسید اما job read-only=160232865085 با وضعیت skipped خاتمه یافت؛ اجرای مدل/provider اثبات نشده است.

## محدوده و ایمنی
- فقط ابزار و سهمیه رایگان؛ توقف در quota، 429، 402، هزینه یا اعتبار نامعلوم.
- confirmation دقیق RUN_READ_ONLY_TEST حفظ شود؛ contents:read، push/shell disabled؛ بدون schedule، trigger خودکار، Router، paid fallback، کارت یا auto-reload.
- هیچ secret خوانده/چاپ/تغییر داده نشود؛ PAPER ONLY؛ هیچ معامله واقعی یا عملیات حساب صرافی.

## اقدام بعدی
اقدام بعدی: تصمیم جداگانه مالک درباره ادغام PR #132. تا روشن‌شدن هزینه/سهمیه رایگان، هیچ dispatch یا provider call اجرا نشود.

## معیار تکمیل
1. CI واحدها روی head نهایی PR موفق است.
2. انتخاب دستی Groq/Nabeghe/Z.ai و نگاشت نام secretها در شاخه ثبت شده است؛ مقدار secretها تأیید یا خوانده نشده.
3. check خودکار Pullfrog skipped بوده؛ اجرای مدل و هزینه/توکن نامعلوم است.
4. ادغام فقط با مجوز جداگانه؛ آزمون read-only فقط پس از اثبات سهمیه رایگان.
5. push، shell، approval و auto-merge خاموش بمانند.
