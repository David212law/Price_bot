# وضعیت جاری پروژه Price_bot

> آخرین به‌روزرسانی: 2026-12-30
> اعتبار: تا 2027-01-06؛ پس از آن بازبینی و تمدید صریح لازم است.
> مرجع نهایی: PROJECT_CONTROL.md و PROJECT_PLAN.md؛ اسناد اجرایی مکمل: docs/STATE.md، docs/PLAN.md و docs/CURRENT_TASK.md.

## مأموریت
پژوهش و PAPER قابل ممیزی برای Aster، Hyperliquid، KuCoin و Wallex؛ PAPER ONLY؛ هیچ معامله واقعی مجاز نیست؛ فقط سبد رژیم جاری فعال باشد.

## وضعیت جاری
- PR #153 در main ادغام شده؛ merge commit: 461ed4a65af011823e95311cfda2fd26b650af6c.
- PR #154 باز است؛ اصلاح workflow و context builder برای عبور task دستیِ مالک در انتظار CI و review است.
- Pullfrog workflow فعلی فقط workflow_dispatch دارد؛ هیچ trigger جدیدی اضافه نشده است.
- محدوده مورد تأیید مالک: بازبینی PR، برچسب‌گذاری Issue و اصلاح CI، فقط با task دستی و تأیید مالک.
- Provider: Groq primary، Z.ai fallback، Nabeghe manual؛ سهمیه/هزینه جاری اثبات نشده؛ billing و fallback پولی ممنوع.
- push restricted و shell disabled باید حفظ شوند؛ هیچ merge یا approval خودکار مجاز نیست.

## ضدفراموشی و بودجه
- پنج سند کامل از یک snapshot واحد خوانده و fingerprint شوند؛ بدون truncate، حدس یا snapshot مخلوط.
- STATE ≤4,000 کاراکتر و ≤50 خط؛ docs/PLAN ≤4,500؛ CURRENT_TASK ≤5,500 کاراکتر.
- نسخه‌های کامل قبلی در docs/history محفوظ‌اند؛ ledger در reports/control_center/action_ledger.md.

## ایمنی
- PAPER ONLY؛ بدون سفارش واقعی، برداشت، انتقال وجه یا تغییر مجوز حساب.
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
