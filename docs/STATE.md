# وضعیت جاری پروژه Price_bot

> آخرین به‌روزرسانی: 2026-12-30
> اعتبار: این وضعیت تا 2027-01-02 معتبر است؛ پس از آن بازبینی و تمدید صریح لازم است.
> مرجع نهایی: PROJECT_CONTROL.md و PROJECT_PLAN.md؛ اسناد اجرایی مکمل: docs/STATE.md، docs/PLAN.md و docs/CURRENT_TASK.md.

## مأموریت
پژوهش و PAPER قابل ممیزی برای Aster، Hyperliquid، KuCoin و Wallex؛ PAPER ONLY؛ هیچ معامله واقعی مجاز نیست؛ فقط سبد رژیم جاری فعال باشد.

## وضعیت جاری
- PR #153 در main ادغام شده؛ merge commit: 461ed4a65af011823e95311cfda2fd26b650af6c.
- مدل اصلی Groq در PR #155 به openai/gpt-oss-120b اصلاح می‌شود؛ groq/compound در 2026-09-21 بازنشسته شده بود. Z.ai با glm-4.7-flash fallback؛ Nabeghe فقط دستی.
- گزارش مالک: Pullfrog run #67 موفق در 4m44s، 559,532 توکن، و کشف ناسازگاری مرتبط با T1 در docs/PLAN.md. این آمار از گزارش انتقال مالک است.
- شواهد GitHub جداگانه: کامنت Pullfrog روی PR #153 اجرای 52610240847 را لغوشده می‌خواند؛ بنابراین آن run موفقیت را تأیید نمی‌کند.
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
