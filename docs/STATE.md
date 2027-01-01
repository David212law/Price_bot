# وضعیت جاری پروژه Price_bot

> آخرین به‌روزرسانی: 2027-01-01
> اعتبار: این وضعیت تا 2027-01-08 معتبر است؛ پس از آن بازبینی و تمدید صریح لازم است.
> مرجع نهایی: PROJECT_CONTROL.md و PROJECT_PLAN.md؛ اسناد اجرایی مکمل: docs/STATE.md، docs/PLAN.md و docs/CURRENT_TASK.md.

## مأموریت
پژوهش و PAPER قابل ممیزی برای Aster، Hyperliquid، KuCoin و Wallex؛ PAPER ONLY؛ هیچ معامله واقعی مجاز نیست؛ فقط سبد رژیم جاری فعال باشد.

## وضعیت جاری
- مبنای snapshot: main در commit 461ed4a65af011823e95311cfda2fd26b650af6c؛ PR #153 ادغام شده است.
- اجرای #67 روی PR #153 success گزارش شده؛ طبق گزارش لاگ، Z.ai با glm-4.7-flash موفق و Groq با groq/compound خطای 404 داشته است. این نتیجه، موفقیت Z.ai را نشان می‌دهد، نه سلامت Groq یا بازبینی فنی کامل کد.
- ترتیب هدف provider: Z.ai primary؛ Groq fallback؛ Nabeghe manual only. مدل Groq به llama-3.3-70b-versatile تغییر هدف داده شده؛ به علت prompt حدود 13.5k token و TPM گزارش‌شده 12k، تا کنترل اندازه ورودی نباید موفقیت آن فرض شود.
- اصلاح انتقال prompt صریح mention و ترتیب provider در شاخه fix/pullfrog-provider-order-prompt-20270101 در حال انجام است؛ هنوز روی main فعال نیست.
- Issue #149 برای آزمون mention/label باز است؛ آزمون نهایی پس از PR و CI انجام می‌شود.
- PR #146 Guard و Pullfrog را ادغام کرده است؛ Ruleset فعال 30702888 هر دو check برابر pullfrog و guard را required می‌کند.
- PR #157: Guard success؛ Pullfrog failure چون Pullfrog app workflow را روی default branch قدیمی اجرا کرده و STATE منقضی را خوانده است؛ هیچ provider اجرا نشده است. PR تا حل مسیر رسمی bootstrap ادغام نمی‌شود.

## ضدفراموشی و بودجه
- پنج سند کامل از یک snapshot واحد خوانده و fingerprint شوند؛ بدون truncate، حدس یا snapshot مخلوط.
- STATE ≤4,000 کاراکتر و ≤50 خط؛ docs/PLAN ≤4,500؛ CURRENT_TASK ≤5,500 کاراکتر.
- نسخه‌های کامل قبلی در docs/history محفوظ‌اند؛ ledger در reports/control_center/action_ledger.md.

## ایمنی
- PAPER ONLY؛ هیچ معامله واقعی مجاز نیست؛ بدون سفارش واقعی، برداشت، انتقال وجه یا تغییر مجوز حساب.
- بدون secret/credential read، print یا write؛ بدون خرید، billing، auto-reload یا fallback پولی.
- خطای quota/402/429/credential یا هزینه نامعلوم یعنی توقف امن.
- push restricted؛ shell disabled؛ هیچ rule/check دور زده نشود.
- Hookdeck خارج از محدوده؛ Bale آرشیو؛ پروژه Sasan جداست.

## فایل‌های اجباری برای مطالعه
PROJECT_CONTROL.md
PROJECT_PLAN.md
docs/STATE.md
docs/PLAN.md
docs/CURRENT_TASK.md
