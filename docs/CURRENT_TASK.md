# کار جاری Price_bot

## کار جاری
- عنوان: راستی‌آزمایی اجرای زمان‌بندی‌شده Bale و آزمون زنده Groq/fallback؛ سپس چرخه واقعی /price؛ بعد آغاز T1 اتصال ابزارها.
- PR #55 با squash ادغام شد: ce69ffe27f6053b4083ac014e47142bb4be4aff8؛ خطای import گزارش‌دهی و نشانگر ناقص STATE رفع شدند.
- CI PR #55: run 50169791293، job 154714457996، head bda95ab4e87301e013c713e85f37ea60d8abb7b9؛ شش suite و 74 تست موفق.
- PR #57 با squash ادغام شد: 5e062f80bb8be2355239441e8862f5d1b76de04b؛ fallback برای Groq HTTP 400 با hint=tool_choice_conflict به Nabeghe سپس Z.ai افزوده شد.
- CI PR #57: run 50170438920، job 154716730400، head ee5e7defda43b5473de0238dae0b008394237daf؛ شش suite و 76 تست موفق. دو تست جدید fallback هر دو مسیر Nabeghe و Z.ai را با mock پاس کردند.
- اولویت provider حفظ شده: Groq ابتدا؛ فقط خطای transient یا tool_choice_conflict به fallback می‌رود؛ احراز هویت و سایر 400ها همچنان fail-fast هستند.
- Health Monitor در نسخه فعلی چهار Workflow فعال را allowlist می‌کند؛ شکست تاریخی run 50154115960 مربوط به revision پیش از PR #52 بود.
- محدودیت باز: هیچ API زنده Groq/Nabeghe/Z.ai فراخوانی نشده و فرمان واقعی /price در Bale نیز هنوز end-to-end تأیید نشده است. ابزار فعلی GitHub امکان workflow_dispatch ندارد.
- ایمنی: هیچ Secret خوانده/چاپ نشده؛ Gateway، poller، Workflow بله، تنظیمات صرافی، PAPER و سفارش تغییر نکرده‌اند.

## کار تکمیل‌شده
- PR #52: Health Monitor و workflow تشخیصی Groq اصلاح؛ CI run 50167049729 موفق.
- PR #55: import عامل گزارش‌دهی و نشانگر fail-closed STATE اصلاح؛ CI run 50169791293 موفق.
- PR #57: fallback برای tool_choice_conflict و regression testهای آن؛ CI run 50170438920 موفق.

## موارد باز
1. مشاهده اجرای زمان‌بندی‌شده Bale پس از PR #55/#57؛ بررسی PASS شدن Health Monitor، Gateway و گزارش‌دهی.
2. اجرای آزمون زنده Groq small-first؛ در صورت شکست tool_choice، تأیید fallback واقعی از log امن و نتیجه provider.
3. آزمون کنترل‌شده پیام واقعی /price و بررسی log/report/offset؛ این مسیر STRICT_READ_ONLY نیست.
4. پس از اثبات چرخه فرمان، آغاز T1 اتصال ابزارهای مستقل و روش read-only؛ بدون خرید، نصب، اتصال حساب یا PAPER.

## اقدام بعدی
بررسی آخرین Bale Actions روی main جدید و سپس اجرای آزمون زنده provider فقط از مسیر مجاز؛ PASS فقط با log/job واقعی.