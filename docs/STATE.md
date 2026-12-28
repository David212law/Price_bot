# وضعیت جاری پروژه Price_bot

> آخرین به‌روزرسانی: 2026-12-28
> اعتبار: این وضعیت تا 2026-12-31 معتبر است؛ پس از آن بازبینی و تمدید صریح لازم است.
> مرجع نهایی: PROJECT_CONTROL.md و PROJECT_PLAN.md؛ اسناد اجرایی مکمل: docs/STATE.md، docs/PLAN.md و docs/CURRENT_TASK.md.

## مأموریت
پژوهش و PAPER قابل ممیزی برای Aster، Hyperliquid، KuCoin و Wallex؛ PAPER ONLY؛ هیچ معامله واقعی مجاز نیست؛ فقط سبد رژیم جاری فعال باشد.

## وضعیت جاری Pullfrog و GitHub
- PR #143 بازیابی مستندات و PR #145 اصلاح validator ادغام شده‌اند.
- PR #146 در 2026-12-28 با squash ادغام شد؛ commit نهایی: bc88401d03c1235982e5bc65efdf8512f5b216bc.
- Guard مسیرهای محافظت‌شده و workflow محدودشده Pullfrog روی main هستند؛ push=restricted و shell=disabled.
- Ruleset شماره 30702888 فعال است؛ required checks دقیقاً pullfrog و guard هستند. هر دو check روی PR #146 موفق شدند.
- اجرای ثبت‌شده Pullfrog run 52328801981: Groq موفق و سپس Nabeghe موفق؛ Z.ai در آن اجرا skipped بود.
- PR #144 بنا به تأیید مالک بسته شد و ادغام نشده است؛ PR #142 نیز قدیمی و superseded است.
- PR #147 باز است و تغییر fallback خودکار سوم Z.ai را پیشنهاد می‌کند؛ این تغییر تا ادغام روی main فعال نیست.
- اجرای دستی PR #147 با run 52334345293 در گیت نهایی «هیچ provider موفق نشد» متوقف شد؛ علت دقیق خطای providerها هنوز از گزارش bot مشخص نیست. اجرای موفق Z.ai اثبات نشده است.
- بازبینی فنی مستقل کد، Issue Triage و CI Fixer هنوز اثبات نشده‌اند.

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
