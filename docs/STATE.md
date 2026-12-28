# وضعیت جاری پروژه Price_bot

> آخرین به‌روزرسانی: 2026-12-28 UTC
> اعتبار: تا 2026-12-31 UTC؛ پس از آن مسیر بازیابی اسناد اجرا شود.
> مرجع: پنج سند مرجع از یک snapshot؛ fingerprints نهایی در ledger همین اقدام.

## مأموریت
پژوهش و PAPER قابل ممیزی برای Aster، Hyperliquid، KuCoin و Wallex؛ فقط PAPER و فقط سبد رژیم جاری.

## اولویت جاری مالک
تکمیل ایمن PR #142 (Guard و Push restricted) پس از بازیابی اسناد و بازبینی مجدد checks روی main تازه.

## ضدفراموشی
- پنج سند کامل از یک snapshot؛ fingerprintها و ledger پیش/پس الزامی.
- STATE ≤4,000 chars و ≤50 خط؛ docs/PLAN ≤4,500 chars؛ CURRENT_TASK ≤5,500 chars.
- نسخه‌های کامل اسناد بزرگ پیشین در docs/history محفوظ‌اند؛ خلاصه اجرایی مرجع جاری است.

## مدیر و Pullfrog
- PR #139 و #140 ادغام شده‌اند؛ run #36 موفق و context پنج‌سندی آماده شد.
- run #36: Groq با HTTP 413 شکست خورد؛ Nabeghe/free موفق شد؛ Z.ai اجرا نشد. این اجرا review فنی کد را اثبات نمی‌کند.
- PR #142 روی شاخه feat/guard-and-restricted-push، head=5925fe089d48da3f18fe739690abafa71ce8bb23؛ checks مربوط به Pullfrog و Guard success؛ PR open و هنوز ادغام نشده.
- PR #142 پیشنهاد می‌کند Guard برای مسیرهای محافظت‌شده فعال شود، push سه مرحله restricted شود، shell disabled بماند و Z.ai از auto fallback حذف شود. تا merge، این موارد روی main فعال محسوب نمی‌شوند.
- بازبینی فنی PR دارای تغییر کد، Issue Triage و CI Fixer هنوز OPEN هستند.
- مالک رایگان‌بودن Groq/Nabeghe/Z.ai را اعلام کرده؛ موجودی/هزینه جاری از شواهد فعلی قابل اثبات نیست. بدون billing/Router/paid fallback؛ خطای quota/402/429/credential یعنی توقف امن.

## ایمنی
- PAPER ONLY؛ بدون سفارش واقعی، برداشت، انتقال وجه یا تغییر مجوز حساب.
- بدون خواندن/چاپ/تغییر secret یا credential؛ بدون خرید، billing، auto-reload یا fallback پولی.
- Hookdeck خارج از محدوده؛ Bale آرشیو و غیرفعال.
- هر تغییر main فقط با مجوز صریح و تمام checks سبز.

## اسناد اجباری
PROJECT_CONTROL.md؛ PROJECT_PLAN.md؛ docs/STATE.md؛ docs/PLAN.md؛ docs/CURRENT_TASK.md.
