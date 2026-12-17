# کار جاری Price_bot

## کار جاری
- عنوان: آزمون زنده Groq و سپس آزمون فرمان واقعی /price؛ بعد آغاز T1 اتصال ابزارها.
- PR #55 با squash ادغام شد: ce69ffe27f6053b4083ac014e47142bb4be4aff8؛ خطای import گزارش‌دهی و نشانگر ناقص STATE رفع شدند.
- CI PR #55: run 50169791293، job 154714457996، head bda95ab4e87301e013c713e85f37ea60d8abb7b9؛ شش suite و 74 تست موفق.
- PR #57 با squash ادغام شد: 5e062f80bb8be2355239441e8862f5d1b76de04b؛ fallback برای Groq HTTP 400 با hint=tool_choice_conflict به Nabeghe سپس Z.ai افزوده شد.
- CI PR #57: run 50170438920، job 154716730400، head ee5e7defda43b5473de0238dae0b008394237daf؛ شش suite و 76 تست موفق.
- راستی‌آزمایی واقعی Bale: rerun از run 50154115960، job 154718272593 موفق؛ Health Monitor PASS، 8 فایل بررسی و 4 Workflow فعال شناسایی شدند؛ پردازش Gateway موفق؛ daily digest با پیام daily_digest_sent ارسال شد.
- offset بله قبل/بعد 59 باقی ماند؛ بنابراین پیام ورودی تازه‌ای در صف نبود و هیچ فرمان /price پردازش نشد. reporting state به 2026-12-17 و health_state به PASS به‌روزرسانی شد.
- محدودیت باز: هیچ API زنده Groq/Nabeghe/Z.ai فراخوانی نشده؛ آزمون واقعی provider و فرمان ورودی /price هنوز باز است.
- ایمنی: هیچ Secret خوانده/چاپ نشده؛ Gateway، poller، Workflow معاملاتی، تنظیمات صرافی، PAPER و سفارش تغییر نکردند.

## کار تکمیل‌شده
- PR #52: Health Monitor و workflow تشخیصی Groq اصلاح؛ CI run 50167049729 موفق.
- PR #55: import عامل گزارش‌دهی و نشانگر fail-closed STATE اصلاح؛ CI run 50169791293 موفق.
- PR #57: fallback برای tool_choice_conflict و regression testهای آن؛ CI run 50170438920 موفق.
- Bale job rerun موفق؛ Health Monitor PASS و daily digest ارسال شد؛ هیچ update ورودی جدیدی برای پردازش وجود نداشت.

## موارد باز
1. آزمون زنده Groq small-first از مسیر push-trigger diagnostic؛ اگر Groq tool-choice error دهد، fallback live را با نتیجه provider بررسی کن.
2. دریافت و پردازش یک پیام واقعی /price در Bale؛ برای این مرحله باید update ورودی واقعی در chat وجود داشته باشد. offset فعلی 59 است.
3. پس از اثبات end-to-end فرمان، شروع T1: ماتریس ابزارهای مستقل و روش اتصال read-only؛ بدون خرید، نصب، اتصال حساب یا PAPER.

## اقدام بعدی
فعال‌سازی trigger محدود push برای Workflow تشخیصی Groq تا بدون نیاز به workflow_dispatch، آزمون small-first خودکار اجرا شود.