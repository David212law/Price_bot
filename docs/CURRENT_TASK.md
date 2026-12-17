# کار جاری Price_bot

## کار جاری
- عنوان: تکمیل آزمون سازگاری Groq و راستی‌آزمایی چرخه مرکز فرماندهی Bale؛ سپس آغاز T1 اتصال ابزارها.
- مبنا: PR #52 در main ادغام شده و Health Monitor چهار Workflow فعال را می‌شناسد.
- شواهد CI: run `50167049729`، head `602c57e7c7f142b821412222d18624fe9026db86`، نتیجه success؛ هر دو مرحله compile و مجموعه تست‌ها موفق.
- شواهد merge: PR #52؛ commit `2e58741f7eb985420e0e14b8b78da779af7e39c2`.
- پاک‌سازی: PR #50 به‌علت قدیمی و تکراری بودن بسته شد؛ merge نشده است.
- محدودیت: run قبلی Groq `49915590856` با 403/1010 شکست خورد؛ User-Agent و اجرای small-first در PR #52 آماده شده اما هنوز مجدداً اجرا نشده است.
- ایمنی: هیچ Secret خوانده/چاپ نشده؛ Bale Gateway، poller، Workflow معاملاتی، PAPER، سفارش و حساب صرافی تغییر نکرده‌اند.

## کار تکمیل‌شده
- PR #49 و #51 پیش‌تر در main ادغام شده‌اند.
- PR #52 ادغام شد؛ allowlist چهار Workflow، regression test دقیق، User-Agent و منطق small-first در main read-back شدند.
- CI run #214 (`50167049729`) موفق شد.
- PR #50 به‌عنوان PR مستنداتی superseded بسته شد.

## موارد باز
1. اجرای دستی `.github/workflows/groq_no_tools_check.yml` از GitHub Actions؛ ابتدا فقط درخواست کوچک.
2. اگر Groq پاسخ معتبر داد، آزمون کنترل‌شده `/price [READ_ONLY_CONTENT]` از Bale؛ توجه: Gateway offset را می‌نویسد، پس STRICT_READ_ONLY نیست.
3. اگر چرخه Bale معتبر شد، شروع T1: ماتریس ابزارهای مستقل و روش اتصال read-only به ChatGPT/Price_bot؛ هیچ خرید/نصب/حساب/کلید/PAPER.
4. طراحی جداگانه STRICT_READ_ONLY و offset پایدار؛ بدون تغییر Gateway در این مرحله.

## اقدام بعدی
اجرای Workflow تشخیصی Groq از GitHub Actions و ثبت نتیجه آن؛ سپس فقط در صورت موفقیت، آزمون Bale و آغاز T1.
