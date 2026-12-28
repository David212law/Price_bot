# کار جاری Price_bot

## کار جاری
به‌روزرسانی کنترل‌شده زنجیره خودکار Pullfrog برای استفاده از Groq، سپس Nabeghe و در نهایت Z.ai؛ سپس بررسی CI و اجرای read-only تأییدی بدون پرداخت.

## وضعیت
- مبنای main پس از ادغام PR #146: bc88401d03c1235982e5bc65efdf8512f5b216bc.
- PR #146 با squash ادغام شد؛ تغییرات Guard و Pullfrog اکنون روی main هستند.
- Ruleset شماره 30702888 فعال است؛ required checks دقیقاً pullfrog و guard هستند.
- هر دو check روی PR #146 موفق شدند.
- اجرای دستی Pullfrog run 52328801981: Groq موفق؛ Nabeghe موفق؛ Z.ai skipped.
- تنظیمات workflow: push restricted و shell disabled؛ auto fallback به‌ترتیب Groq → Nabeghe → Z.ai؛ اجرای Z.ai پس از شکست دو مرحله قبلی.
- PR #144 و PR #142 شاخه‌های قدیمی و superseded هستند و نباید ادغام شوند.
- پنج سند مرجع باید پیش از هر اقدام از یک snapshot واحد main کامل خوانده شوند؛ وضعیت منقضی یا متناقض یعنی fail-closed.
- هیچ secret/credential، billing، paid fallback، معامله واقعی یا PAPER مجاز نیست.

## محدوده و ایمنی
- فقط بررسی read-only و مستندات/PR کنترل‌شده؛ بدون force push، تغییر secrets/permissions، خرید یا fallback پولی.
- shell همواره disabled؛ push فقط restricted.
- Hookdeck خارج از محدوده؛ Bale آرشیو و غیرفعال؛ PAPER ONLY.

## اقدام بعدی
پس از تأیید checks و read-back روی PR، در صورت امکان اجرای دستی read-only با provider=auto و بررسی اینکه Z.ai فقط پس از شکست Groq و Nabeghe فراخوانی می‌شود؛ بدون دور زدن quota یا پرداخت.

## معیار تکمیل
1. پنج سند کامل، هم‌خوان و در بودجه؛ fingerprints از main واحد.
2. validator واقعی scripts/project_control.py روی پنج سند PASS.
3. Ruleset فعال و required checks برابر pullfrog و guard؛ read-back مستقیم.
4. push restricted و shell disabled باقی بمانند؛ هیچ secret یا billing دست‌کاری نشود.
5. شواهد مستقل برای review واقعی کد، Issue Triage و CI Fixer؛ تا آن زمان این قابلیت‌ها OPEN بمانند.
