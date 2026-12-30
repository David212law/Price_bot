# وضعیت جاری پروژه Price_bot

> آخرین به‌روزرسانی: 2026-12-30
> اعتبار: این وضعیت تا 2027-01-02 معتبر است؛ پس از آن بازبینی و تمدید صریح لازم است.
> مرجع نهایی: PROJECT_CONTROL.md و PROJECT_PLAN.md؛ اسناد اجرایی مکمل: docs/STATE.md، docs/PLAN.md و docs/CURRENT_TASK.md.

## مأموریت
پژوهش و PAPER قابل ممیزی برای Aster، Hyperliquid، KuCoin و Wallex؛ PAPER ONLY؛ هیچ معامله واقعی مجاز نیست؛ فقط سبد رژیم جاری فعال باشد.

## وضعیت جاری
- PR #153 در main ادغام شده؛ merge commit: 461ed4a65af011823e95311cfda2fd26b650af6c.
- مدل اصلی Groq در PR #155 به openai/gpt-oss-120b اصلاح می‌شود؛ groq/compound در 2026-09-21 بازنشسته شده بود. Z.ai با glm-4.7-flash fallback؛ Nabeghe فقط دستی.
- گزارش مالک از run #67: موفقیت کلی در 4m44s و 559,532 توکن؛ لاگ مستقیم GitHub run 52610328281 نشان می‌دهد Groq با groq/compound خطای 404 داده و Z.ai با glm-4.7-flash ادامه را موفق کرده است. بنابراین موفقیت کلی run #67، موفقیت Groq را اثبات نمی‌کند.
- run #69 (52806508069) نیز برای groq/compound خطای 404 «model does not exist or you do not have access» ثبت کرده؛ Z.ai سپس 429 گرفته است. علت شکست Groq در این دو run، مدل/دسترسی است نه quota.
- run #34 (52158710818) از Groq با openai/gpt-oss-120b استفاده کرد اما درخواست 13,214 توکنی از TPM limit=8,000 فراتر رفت (413)؛ سپس Nabeghe fallback اجرا شد. در نتیجه مشکل مستقل دیگری، اندازه درخواست/TPM است.
- run #70 (52807525311) برای Review PR #155 نیز failure شد؛ لاگ شروع job خطای BlobNotFound نشان می‌دهد و به provider/model نرسید.
- Issue #149: کامنت منشن قبلی ثبت شده، اما run 52359489668 در Final gate شکست خورد؛ برچسب‌گذاری موفق هنوز اثبات نشده است.
- اصلاح Prompt و جایگزینی مدل Groq بازنشسته با openai/gpt-oss-120b در PR #155 است؛ پس از commit نهایی، Guard run شماره 52807565058 queued شد و وضعیت Pullfrog check هنوز باید بازخوانی شود. آزمون Issue #149 فقط پس از merge مجاز انجام شود.
- validator فعلی در scripts/project_control.py وجود رشته T1 را می‌سنجد؛ docs/PLAN.md فعلی T1 را دارد. heading مستقل ## T1 بدون شاهد خطای دقیق اضافه نمی‌شود.

## ضدفراموشی و بودجه
- پنج سند کامل از یک snapshot واحد خوانده و fingerprint شوند؛ بدون truncate، حدس یا snapshot مخلوط.
- STATE ≤4,000 کاراکتر و ≤50 خط؛ docs/PLAN ≤4,500؛ CURRENT_TASK ≤5,500 کاراکتر.
- نسخه‌های کامل قبلی در docs/history محفوظ‌اند؛ ledger در reports/control_center/action_ledger.md.

## ایمنی
- PAPER ONLY؛ هیچ معامله واقعی مجاز نیست؛ بدون سفارش واقعی، برداشت، انتقال وجه یا تغییر مجوز حساب.
- بدون secret/credential read، print یا write؛ بدون خرید، billing، auto-reload یا fallback پولی.
- خطای quota/402/429/credential یا هزینه نامعلوم یعنی توقف امن.
- فقط سبد رژیم جاری فعال باشد؛ سبد چنداستراتژی با کنترل ریسک و اعتبارسنجی.
- push restricted؛ shell disabled؛ هیچ bypass یا تغییر Ruleset در این اقدام انجام نمی‌شود.
- Hookdeck خارج از محدوده؛ Bale آرشیو؛ پروژه Sasan جداست.

## فایل‌های اجباری برای مطالعه
PROJECT_CONTROL.md
PROJECT_PLAN.md
docs/STATE.md
docs/PLAN.md
docs/CURRENT_TASK.md
