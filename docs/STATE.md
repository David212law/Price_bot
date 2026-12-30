# وضعیت جاری پروژه Price_bot

> آخرین به‌روزرسانی: 2026-12-30
> اعتبار: این وضعیت تا 2026-12-31 معتبر است؛ پس از آن بازبینی و تمدید صریح لازم است.
> مرجع نهایی: PROJECT_CONTROL.md و PROJECT_PLAN.md؛ اسناد اجرایی مکمل: docs/STATE.md، docs/PLAN.md و docs/CURRENT_TASK.md.

## مأموریت
پژوهش و PAPER قابل ممیزی برای Aster، Hyperliquid، KuCoin و Wallex؛ PAPER ONLY؛ هیچ معامله واقعی مجاز نیست؛ فقط سبد رژیم جاری فعال باشد.

## وضعیت جاری
- PR #153 ادغام شده است؛ merge commit=`461ed4a65af011823e95311cfda2fd26b650af6c`.
- اجرای #67: طبق گزارش مالک، Groq با `groq/compound` خطای 404 داد و Z.ai `glm-4.7-flash` موفق شد؛ هزینه/سهمیه واقعی از این نتیجه اثبات نمی‌شود.
- Issue #149 باز است و هنوز برچسبی ندارد؛ دو کامنت قبلی شامل درخواست برچسب‌گذاری و گزارش شکست providerهاست.
- Provider order پیشنهادی و ثبت‌شده: Z.ai primary → Groq `llama-3.3-70b-versatile` fallback؛ Nabeghe manual-only. Groq با TPM اعلامی 12k برای prompt حدود 13.5k ممکن است 413 بدهد.
- هیچ تغییر در secrets، workflow permissions، billing، push restricted یا shell disabled مجاز نیست؛ Issue labeling نیازمند مجوز نوشتن معتبر است.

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
