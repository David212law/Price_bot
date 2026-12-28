# وضعیت جاری پروژه Price_bot

> آخرین به‌روزرسانی: 2026-12-28
> اعتبار: این وضعیت تا 2026-12-31 معتبر است؛ پس از آن بازبینی و تمدید صریح لازم است.
> مرجع نهایی: PROJECT_CONTROL.md و PROJECT_PLAN.md؛ اسناد اجرایی مکمل: docs/STATE.md، docs/PLAN.md و docs/CURRENT_TASK.md.

## مأموریت
پژوهش و PAPER قابل ممیزی برای Aster، Hyperliquid، KuCoin و Wallex؛ PAPER ONLY؛ هیچ معامله واقعی مجاز نیست؛ فقط سبد رژیم جاری فعال باشد.

## وضعیت جاری
- PR #143 بازیابی مستندات را ادغام کرده است.
- PR #144 باز است؛ Guard check برای head فعلی success است، اما Pullfrog به‌علت markerهای مفقود اسناد main در context gate شکست خورده است.
- Ruleset main طبق read-back فقط pullfrog را required می‌کند؛ guard فعلاً required نیست. هیچ bypass یا ادغام بدون checks مجاز نیست.
- Providerها: Groq، Nabeghe و Z.ai؛ auto fallback فقط Groq → Nabeghe؛ Z.ai دستی. سهمیه/هزینه جاری اثبات نشده؛ billing و fallback پولی ممنوع.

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
