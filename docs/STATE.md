# وضعیت جاری پروژه Price_bot

> آخرین به‌روزرسانی: 2026-12-28
> اعتبار: این وضعیت تا 2026-12-31 معتبر است؛ پس از آن بازبینی و تمدید صریح لازم است.
> مرجع نهایی: PROJECT_CONTROL.md و PROJECT_PLAN.md؛ اسناد اجرایی مکمل: docs/STATE.md، docs/PLAN.md و docs/CURRENT_TASK.md.

## مأموریت
پژوهش و PAPER قابل ممیزی برای Aster، Hyperliquid، KuCoin و Wallex؛ PAPER ONLY؛ هیچ معامله واقعی مجاز نیست؛ فقط سبد رژیم جاری فعال باشد.

## وضعیت جاری Pullfrog و GitHub
- PR #143 بازیابی مستندات و PR #145 اصلاح validator ادغام شده‌اند.
- PR #146 در 2026-12-28 با روش squash ادغام شد؛ commit نهایی: bc88401d03c1235982e5bc65efdf8512f5b216bc.
- تغییرات PR #146 شامل Guard برای مسیرهای محافظت‌شده در PRهای Pullfrog و workflow محدودشده Pullfrog است؛ push=restricted و shell=disabled.
- Ruleset شماره 30702888 روی main فعال است؛ required checks دقیقاً pullfrog و guard هستند. read-only از فهرست حذف شد، چون job دستی workflow_dispatch یک check مستقل PR نیست.
- هر دو check روی PR #146 موفق شدند: Pullfrog و Guard.
- اجرای ثبت‌شده Pullfrog run 52328801981: Groq موفق و سپس Nabeghe موفق؛ Z.ai در آن اجرا skipped بود. تغییر جدید، Z.ai را در مسیر auto به fallback سوم تبدیل می‌کند؛ هنوز اجرای واقعی این مسیر جدید تأیید نشده است.
- PR #144 و PR #142 شاخه‌های قدیمی و superseded هستند؛ PR #144 به‌دلیل مبنای قدیمی نباید ادغام شود.
- اجرای Issue Triage، CI Fixer و بازبینی فنی مستقل کد هنوز اثبات نشده است.

## ضدفراموشی و بودجه
- پنج سند کامل از یک snapshot واحد خوانده و fingerprint شوند؛ بدون truncate، حدس یا snapshot مخلوط.
- STATE ≤4,000 کاراکتر و ≤50 خط؛ docs/PLAN ≤4,500؛ CURRENT_TASK ≤5,500 کاراکتر.
- نسخه‌های کامل قبلی در docs/history محفوظ‌اند؛ ledger در reports/control_center/action_ledger.md.

## ایمنی
- PAPER ONLY؛ هیچ معامله واقعی مجاز نیست؛ بدون سفارش واقعی، برداشت، انتقال وجه یا تغییر مجوز حساب.
- بدون secret/credential read، print یا write؛ بدون خرید، billing، auto-reload یا fallback پولی.
- خطای quota/402/429/credential یا هزینه نامعلوم یعنی توقف امن.
- فقط سبد رژیم جاری فعال باشد؛ سبد چنداستراتژی با کنترل ریسک و اعتبارسنجی.
- Hookdeck خارج از محدوده؛ Bale آرشیو؛ پروژه Sasan جداست.

## فایل‌های اجباری برای مطالعه
PROJECT_CONTROL.md
PROJECT_PLAN.md
docs/STATE.md
docs/PLAN.md
docs/CURRENT_TASK.md
