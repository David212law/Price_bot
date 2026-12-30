# کار جاری Price_bot

## کار جاری
تکمیل تغییر کنترل‌شده Pullfrog برای ترتیب providerها و همگام‌سازی اسناد؛ حفظ گیت پنج‌سندی و read-only context تا زمانی که مسیر مجاز Issue labeling و دسترسی لازم جداگانه اثبات شود.

## وضعیت
- مبنای شاخه: `461ed4a65af011823e95311cfda2fd26b650af6c` (merge commit PR #153).
- PR #153 ادغام شده؛ اجرای #67 طبق گزارش مالک: Z.ai `glm-4.7-flash` موفق، Groq `groq/compound` با 404 نامعتبر.
- مدل Groq fallback به `llama-3.3-70b-versatile` تغییر می‌کند؛ به‌دلیل TPM احتمالی 12k، خطای 413 محتمل و توقف امن لازم است.
- Issue #149 باز و بدون label است؛ validator فعلی فقط marker متنی `T1` را لازم دارد، نه heading مستقل `## T1`.
- Nabeghe manual-only؛ بدون secrets، permission changes، billing، paid fallback یا auto-reload.

## محدوده و ایمنی
- Z.ai primary؛ Groq fallback فقط پس از شکست Z.ai؛ Nabeghe manual-only.
- `push: restricted` و `shell: disabled` حفظ شوند؛ PAPER ONLY؛ هیچ معامله واقعی مجاز نیست.
- پنج سند کامل از یک snapshot و fingerprintهای متناظر؛ بدون force push یا بازنویسی تاریخچه.
- prompt ثابت ضدفراموشی read-only است؛ ورودی دلخواه نباید آن را دور بزند یا مجوز نوشتن را القا کند.

## اقدام بعدی
پس از read-back و CI روی PR، تصمیم‌گیری درباره prompt سفارشی/Issue labeling فقط در محدوده‌ای انجام شود که مجوز GitHub و کنترل‌های ایمنی آن مستند و تأیید شده باشند.

## معیار تکمیل
1. Z.ai primary و Groq fallback با مدل تعیین‌شده؛ Nabeghe manual-only.
2. پنج سند هم‌خوان، کامل و در سقف‌های تعیین‌شده.
3. `push: restricted` و `shell: disabled` حفظ شده باشند.
4. CI سبز و diff بررسی‌شده؛ ادغام فقط با مجوز صریح و بدون bypass checks.
5. Issue labeling تا اثبات مجوز نوشتن و سیاست محدود، OPEN بماند.
