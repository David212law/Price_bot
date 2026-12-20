# کار جاری Price_bot

## کار جاری
- اولویت مالک: بازگرداندن دستیار Groq از آرشیو و رفع خطا طبق گزارش 2026-12-20؛ هم‌زمان بررسی ابزارهای آماده کم‌کدنویسی برای برنامه‌نویس و بازبین مستقل.
- شاخه کاری: restore-groq-assistant-20261220، مبنا main=1468fd4be72a0e01bbf662f48880ddcf351e05d0.
- اقدام پیشینی در action_ledger با شناسه ACT-20261220-RESTORE-GROQ-ASSISTANT ثبت شده است.
- PR #114 باز است؛ CI نهایی PASS و رویداد PR review با Groq موفق بوده و کامنت واقعی ثبت شده است. Groq هنوز در main ادغام نشده؛ manual dispatch، Issue triage و گزارش روزانه هنوز آزموده نشده‌اند.
- 403 علت قطعی ندارد؛ User-Agent یک فرضیه است و response body باید بررسی شود.
- Pullfrog و CodeRabbit نامزدهای ارزیابی‌اند؛ نصب/اتصال آن‌ها منوط به اقدام مالک است.
- Bale کاملاً آرشیو و غیرفعال باقی می‌ماند؛ هیچ workflow یا transport آن احیا نمی‌شود.
- مدیر اجرایی ChatGPT همچنان PAUSED است و فقط نقش هماهنگ‌کننده دارد.

## محدوده و مجوز
- مجاز: بازگردانی فایل Groq و workflow مربوط، اصلاح تشخیص خطای API، به‌روزرسانی اسناد و تست‌های لازم از طریق PR مستقل.
- Workflow فقط contents:read، pull-requests:write و issues:write؛ هیچ contents write، merge خودکار، PAPER یا معامله واقعی.
- Secret موجود GROQ_API_KEY فقط از GitHub Actions secret خوانده شود؛ مقدار آن هرگز نمایش/ثبت نشود.
- هیچ نصب/اتصال برنامه ثالث، خرید، billing، تغییر secret/permission، حساب، branch protection یا منطق معاملاتی بدون مجوز جداگانه.
- پایان سهمیه رایگان یا نیاز به پرداخت = توقف امن.

## اقدام بعدی
- تصمیم مالک درباره merge کردن PR #114؛ پس از merge اجرای دستی workflow_dispatch و سپس آزمون Issue triage و گزارش روزانه.
- پس از آن، ارزیابی Pullfrog و CodeRabbit در حالت review-only و بدون نصب/اتصال خودکار.
- PAPER ONLY؛ معامله واقعی، سفارش، برداشت و انتقال وجه ممنوع.
