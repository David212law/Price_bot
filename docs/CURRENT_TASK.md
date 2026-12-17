# کار جاری Price_bot

## کار جاری
- عنوان: تکمیل یک آزمون واقعی پیام ورودی /price در Bale؛ سپس آغاز T1 اتصال ابزارهای مستقل.
- PR #55 ادغام شد: import عامل گزارش‌دهی و نشانگر دقیق PAPER-only در STATE اصلاح شدند؛ CI run 50169791293، شش suite و 74 تست موفق.
- PR #57 ادغام شد: خطای Groq HTTP 400 با hint=tool_choice_conflict به مسیر fallback هدایت می‌شود؛ CI run 50170438920، شش suite و 76 تست موفق.
- PR #61 ادغام شد: diagnostic با push محدود به تغییر فایل خودش اجرا می‌شود؛ CI run 50171381338، شش suite و 77 تست موفق.
- PR #62 تا #64 ادغام شدند: synthetic tool-call/follow-up از مسیر production call_groq؛ اصلاح import و checkout آزمایش؛ CI runهای 50171842022، 50172185740 و 50172454377 به‌ترتیب 77، 78 و 78 تست موفق.
- Groq no-tools live run 50171456520: small=87 bytes و large=30,088 bytes، هر دو HTTP 200 / PASS؛ artifact 17171715228.
- Groq tool-call live run 50172550557، job 154724127802: TOOL_CALL_PROBE PASS؛ FIRST_PROVIDER=groq و FOLLOWUP_PROVIDER=groq؛ TOOL_EXECUTED=false؛ artifact 17170981752.
- دو اجرای آزمایشی پیشین (50171936567 و 50172303626) پیش از ارسال tool-call API به‌علت import/checkout ناقص متوقف شدند؛ PR #63/#64 اصلاح کردند؛ run نهایی موفق است.
- fallback live در این آزمون فعال نشد چون Groq موفق بود. تست‌های mock در PR #57 مسیر Nabeghe و Z.ai را ثابت کردند؛ در GitHub Actions مقدار NABEGHE_API_KEY خالی و ZHIPU_API_KEY پیکربندی شده است؛ مقدار secret چاپ نشده.
- Bale rerun run 50154115960، job 154718272593 موفق: Health Monitor PASS، Gateway موفق، daily_digest_sent؛ offset قبل/بعد 59 بود و پیام ورودی جدیدی وجود نداشت.
- محدودیت باز: هیچ پیام واقعی /price از Bale وارد صف نشده؛ بنابراین چرخه واقعی inbound→control_center→reply هنوز end-to-end تأیید نشده است.
- ایمنی: هیچ Secret خوانده/چاپ نشده؛ Gateway/poller و workflow معاملاتی تغییر نکردند؛ هیچ PAPER، سفارش یا عملیات صرافی اجرا نشد.

## کار تکمیل‌شده
- Health Monitor و عامل گزارش‌دهی Bale پس از PR #52/#55 در rerun واقعی PASS شدند.
- Groq no-tools کوچک/بزرگ و tool-call/follow-up مصنوعی از مسیر تابع production هر دو live PASS شدند.
- منطق fallback برای خطای مشخص tool_choice_conflict با دو تست mock برای Nabeghe و Z.ai پوشش داده شد.

## موارد باز
1. آزمون یک پیام واقعی /price در Bale و بررسی پاسخ، گزارش و offset؛ offset فعلی 59 است و هیچ update ورودی جدیدی در آخرین poll نبود.
2. اگر در اجرای واقعی Groq خطای tool_choice_conflict رخ دهد، بررسی اینکه fallback به Z.ai (با توجه به نبود Nabeghe key) موفق می‌شود؛ fallback live هنوز تحریک نشده است.
3. پس از تأیید inbound /price، آغاز T1: ماتریس ابزارهای مستقل و روش اتصال read-only؛ بدون خرید، نصب، اتصال حساب یا PAPER.

## اقدام بعدی
بررسی امکان دریافت یک پیام ورودی کنترل‌شده /price؛ هیچ ابزار متصل فعلی برای ارسال پیام ورودی به Bale وجود ندارد. تا آن زمان ادعای end-to-end کامل نکن.