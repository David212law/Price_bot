# وضعیت جاری پروژه Price_bot

> آخرین به‌روزرسانی: 2026-12-28 UTC
> اعتبار: تا 2026-12-31 UTC؛ پس از آن مسیر بازیابی اسناد اجرا شود.
> مرجع: پنج سند مرجع از یک snapshot؛ fingerprints نهایی در ledger همین اقدام.

## مأموریت
پژوهش و PAPER قابل ممیزی برای Aster، Hyperliquid، KuCoin و Wallex؛ فقط PAPER و فقط سبد رژیم جاری.

## اولویت جاری مالک
تکمیل PR #144 برای Guard و Push restricted؛ PR #142 قدیمی به‌دلیل تغییرات مستنداتی منسوخ، superseded شده است.

## ضدفراموشی
- پنج سند کامل از یک snapshot؛ fingerprintها و ledger پیش/پس الزامی.
- STATE ≤4,000 chars و ≤50 خط؛ docs/PLAN ≤4,500 chars؛ CURRENT_TASK ≤5,500 chars.
- نسخه‌های کامل اسناد بزرگ پیشین در docs/history محفوظ‌اند؛ خلاصه اجرایی مرجع جاری است.

## مدیر و Pullfrog
- PR #139 و #140 ادغام شده‌اند؛ run #36 موفق و context پنج‌سندی آماده شد.
- run #36: Groq با HTTP 413 شکست خورد؛ Nabeghe/free موفق شد؛ Z.ai اجرا نشد. این اجرا review فنی کد را اثبات نمی‌کند.
- PR #143 بازیابی مستندات ادغام شد؛ merge commit=c52d3505a596684ce904f20e3b26b10f8e19d578؛ پنج سند از main بازخوانی و بودجه‌ها PASS شدند.
- PR #142 قدیمی superseded شد؛ شاخه آن ۵ commit جلو و ۱ commit عقب از main بود و تغییرات مستنداتی آن نباید روی اسناد بازیابی‌شده بازنویسی شود.
- PR #144 روی شاخه feat/guard-restricted-main-20261228 تغییرات workflow را از main تازه بازسازی کرده است: Guard برای پنج سند/دفتر/تاریخچه و مسیرهای محافظت‌شده؛ سه مرحله push=restricted و shell=disabled؛ auto فقط Groq→Nabeghe؛ Z.ai دستی.
- Ruleset فعال main موقتاً فقط pullfrog را required می‌کند؛ پس از موفقیت checks در PR #144، guard باید دوباره required شود. تا merge، Guard و Push restricted روی main فعال نیستند.
- بازبینی فنی PR دارای تغییر کد، Issue Triage و CI Fixer هنوز OPEN هستند.
- مالک رایگان‌بودن Groq/Nabeghe/Z.ai را اعلام کرده؛ موجودی/هزینه جاری از شواهد فعلی قابل اثبات نیست. بدون billing/Router/paid fallback؛ خطای quota/402/429/credential یعنی توقف امن.

## ایمنی
- PAPER ONLY؛ بدون سفارش واقعی، برداشت، انتقال وجه یا تغییر مجوز حساب.
- بدون خواندن/چاپ/تغییر secret یا credential؛ بدون خرید، billing، auto-reload یا fallback پولی.
- Hookdeck خارج از محدوده؛ Bale آرشیو و غیرفعال.
- هر تغییر main فقط با مجوز صریح و تمام checks سبز.

## اسناد اجباری
PROJECT_CONTROL.md؛ PROJECT_PLAN.md؛ docs/STATE.md؛ docs/PLAN.md؛ docs/CURRENT_TASK.md.
