# کار جاری Price_bot

## کار جاری
تکمیل PR #142 پس از ادغام بازیابی اسناد: همگام‌سازی شاخه با main، بازبینی diff و checks، و فعال‌سازی Guard و Push restricted فقط پس از عبور کامل گیت.

## وضعیت
- بازیابی اسناد در شاخه مستقل docs/anti-forgetfulness-recovery-20261228 در حال انجام است.
- PR #142 با head 5925fe089d48da3f18fe739690abafa71ce8bb23؛ checks Pullfrog و Guard برای آن success گزارش شده‌اند؛ PR هنوز open است.
- تغییرات PR #142 تا ادغام روی main فعال نیستند.
- Pullfrog run #36 موفق بود؛ Groq با 413 شکست خورد و Nabeghe/free موفق شد؛ Z.ai اجرا نشد.
- هیچ Secret، credential، billing، PAPER یا معامله واقعی مجاز نیست.

## محدوده و ایمنی
- فقط شاخه و PR کنترل‌شده؛ بدون force push، تغییر secrets/permissions، خرید یا fallback پولی.
- shell همواره disabled؛ Push فقط restricted و فقط پس از پذیرش PR #142.
- Hookdeck خارج از محدوده؛ Bale آرشیو و غیرفعال؛ PAPER ONLY.

## اقدام بعدی
پس از ادغام مجاز PR بازیابی مستندات، PR #142 را با main تازه همگام کن و تمام checks و diff را دوباره بررسی کن.

## معیار تکمیل
1. پنج سند کامل، هم‌خوان و در بودجه؛ fingerprints از main واحد.
2. PR #142 بدون تعارض، diff امن و تمام checks سبز.
3. Guard و push restricted روی main با read-back مستقیم تأیید شوند؛ shell disabled باقی بماند.
4. بازبینی واقعی PR دارای کد، Issue Triage و CI Fixer جداگانه OPEN بمانند تا شواهد مستقل ارائه شود.
