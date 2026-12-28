# کار جاری Price_bot

## کار جاری
رفع ناسازگاری پنج سند مرجع با validator واقعی scripts/project_control.py، سپس اجرای مجدد گیت Pullfrog و Guard و تکمیل PR #144 فقط با checks سبز و قواعد branch protection برقرار.

## وضعیت
- مبنای main: c52d3505a596684ce904f20e3b26b10f8e19d578.
- PR #144 با head fa6741e453b95c8eb954e389e03c692c2f736ae6 باز است.
- Guard check برای head فعلی success گزارش شده؛ Pullfrog در context gate به‌علت markerهای مفقود اسناد main شکست خورده و providerها اجرا نشده‌اند.
- PR #143 ادغام شده؛ نسخه‌های کامل قبلی اسناد در docs/history محفوظند.
- Ruleset main طبق read-back فقط pullfrog را required می‌کند؛ guard فعلاً required نیست. هیچ الزام اجباری بدون ثبت و بازگردانی کنترل‌شده حذف نشود.
- هیچ secret، credential، billing، معامله واقعی یا PAPER مجاز نیست.

## محدوده و ایمنی
- فقط شاخه و PR کنترل‌شده؛ بدون force push، تغییر secrets/permissions، خرید یا fallback پولی.
- shell همواره disabled؛ push فقط restricted پس از پذیرش PR و فعال‌سازی قواعد لازم.
- Hookdeck خارج از محدوده؛ Bale آرشیو و غیرفعال؛ PAPER ONLY.

## اقدام بعدی
پس از اصلاح اسناد و تأیید read-back، قواعد required checks را فقط در بازه کنترل‌شده و با ثبت ledger به وضعیت کامل برگردان؛ سپس Pullfrog را دوباره اجرا و PR #144 را فقط با هر دو check سبز و head ثابت بررسی کن.

## معیار تکمیل
1. پنج سند کامل، هم‌خوان و در بودجه؛ fingerprints از main واحد.
2. validator واقعی scripts/project_control.py روی پنج سند PASS.
3. PR #144 بدون تعارض، diff امن و تمام checks سبز.
4. Guard و Pullfrog هر دو روی main required و با read-back مستقیم تأیید شوند؛ shell disabled باقی بماند.
5. بازبینی واقعی PR دارای کد، Issue Triage و CI Fixer جداگانه OPEN بمانند تا شواهد مستقل ارائه شود.
