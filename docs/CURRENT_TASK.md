# کار جاری Price_bot

## کار جاری
تکمیل PR #144 برای فعال‌سازی کنترل‌شده Guard و Push restricted روی main، بدون بازگرداندن مستندات قدیمی PR #142.

## وضعیت
- PR #143 بازیابی مستندات ادغام شد؛ merge commit: `c52d3505a596684ce904f20e3b26b10f8e19d578`.
- پنج سند مرجع از snapshot واحد main بازخوانی شدند؛ PROJECT_CONTROL=4409، PROJECT_PLAN=3883، STATE=1912، PLAN=3102، CURRENT_TASK=1322 کاراکتر؛ STATE=34 خط.
- PR #142 به‌دلیل عقب‌ماندگی از main و تغییرات مستنداتی قدیمی superseded شد.
- PR #144 روی شاخه `feat/guard-restricted-main-20261228` از main تازه ساخته شده؛ Guard و Pullfrog workflow بازسازی شده‌اند.
- Guard پنج سند مرجع، action ledger، docs/history و مسیرهای محافظت‌شده را برای PRهای Pullfrog مسدود می‌کند.
- سه مرحله Pullfrog دارای push=restricted و shell=disabled؛ auto فقط Groq→Nabeghe؛ Z.ai فقط دستی.
- Ruleset فعال main (ID 30702888) موقتاً فقط pullfrog را required می‌کند؛ پس از موفقیت checks در PR #144، guard باید دوباره required شود.
- هیچ Secret/credential، billing، PAPER یا معامله واقعی انجام نشده است.

## محدوده و ایمنی
- فقط شاخه و PR کنترل‌شده؛ بدون force push، تغییر secrets/permissions، خرید یا fallback پولی.
- shell همواره disabled؛ Push فقط restricted.
- Hookdeck خارج از محدوده؛ Bale آرشیو و غیرفعال؛ PAPER ONLY.

## اقدام بعدی
پس از سبزشدن checkهای PR #144، الزام guard را در Ruleset دوباره فعال کن؛ سپس فقط با هر دو check سبز و head ثابت PR را ادغام کن.

## معیار تکمیل
1. Guard و Pullfrog هر دو required و سبز باشند.
2. auto فقط Groq→Nabeghe؛ Z.ai دستی؛ سه مرحله push=restricted و shell=disabled.
3. پنج سند و action ledger از main پس از merge بازخوانی و ثبت شوند.
4. بازبینی واقعی PR دارای کد، Issue Triage و CI Fixer جداگانه OPEN بمانند تا شواهد مستقل ارائه شود.
