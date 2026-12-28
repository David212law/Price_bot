# کار جاری Price_bot

## کار جاری
تشخیص read-only علت شکست زنجیره Provider در اجرای Pullfrog مرتبط با PR #147؛ تا تعیین علت، هیچ اجرای مجدد Provider انجام نشود.

## وضعیت
- main مبنا: bc88401d03c1235982e5bc65efdf8512f5b216bc؛ PR #146 روی main ادغام شده است.
- PR #144 بنا به تأیید مالک بسته و منسوخ شد؛ ادغام نشده است. PR #142 نیز superseded است.
- PR #147 باز است؛ head پیش از این همگام‌سازی: 7d8d171add9cb1737fdb6887018198bdaade8ca9.
- اجرای دستی Pullfrog run 52334345293 در گیت نهایی «هیچ provider موفق نشد» شکست خورد؛ گزارش bot علت دقیق شکست هر provider را مشخص نمی‌کند.
- زنجیره پیشنهادی PR #147: Groq → Nabeghe → Z.ai؛ اجرای موفق Z.ai در run یادشده اثبات نشده است.
- تغییرات PR #147 تا ادغام، روی main فعال نیستند.
- Ruleset شماره 30702888 طبق read-back پیشین دو check یعنی pullfrog و guard را required می‌کند.
- push restricted و shell disabled؛ بدون secret/credential، billing، paid fallback، PAPER یا معامله.

## محدوده و ایمنی
- فقط بررسی logهای GitHub به‌صورت GET/read-only و اصلاح مستندات/PR کنترل‌شده.
- بدون workflow dispatch، provider retry، تغییر secret/permission، خرید یا fallback پولی.
- Hookdeck خارج از محدوده؛ Bale آرشیو؛ پروژه Sasan جداست.

## اقدام بعدی
دریافت و بررسی logهای job مربوط به run 52334345293، بدون چاپ یا افشای هرگونه secret/credential؛ علت هر provider جداگانه ثبت شود.

## معیار تکمیل
1. پنج سند کامل، هم‌خوان و در بودجه؛ fingerprints از یک snapshot واحد.
2. validator واقعی scripts/project_control.py روی پنج سند PASS.
3. علت توقف هر provider با شواهد log مشخص شود یا در صورت نبود log، «نامشخص» ثبت شود.
4. PR #147 checks لازم را روی head ثابت با موفقیت بگذراند.
5. هیچ provider retry، secret access، billing، PAPER یا معامله تا رفع علت و مجوز بعدی انجام نشود.
