# کار جاری Price_bot

## کار جاری
تکمیل اصلاح Pullfrog پس از بازیابی اسناد: Z.ai به‌عنوان provider اصلی، Groq به‌عنوان fallback با مدل معتبر، Nabeghe دستی، و عبور prompt صریح mention به providerها؛ سپس آزمون کنترل‌شده Issue #149.

## وضعیت
- مبنای main: 461ed4a65af011823e95311cfda2fd26b650af6c؛ PR #153 ادغام شده است.
- اجرای #67 روی PR #153 success گزارش شده؛ Z.ai با glm-4.7-flash موفق بوده و Groq با groq/compound خطای 404 داده است.
- مدل Groq هدف llama-3.3-70b-versatile است؛ چون prompt گزارش‌شده حدود 13.5k token و TPM مدل حدود 12k است، موفقیت آن بدون کاهش/کنترل prompt تضمین نیست.
- Provider quota/cost فعلی اثبات نشده؛ هیچ billing، paid fallback یا auto-reload مجاز نیست.
- Guard و Pullfrog check در PR #146 ادغام شده‌اند؛ وضعیت required checks باید با read-back مستقیم حفظ شود.
- push restricted؛ shell disabled؛ PAPER ONLY؛ بدون secret read/write یا تغییر permission.

## محدوده و ایمنی
- فقط شاخه مستقل و PR؛ بدون force push، secret/credential، خرید، billing، پرداخت یا fallback پولی.
- خطای 402/429/quota/credential یا هزینه نامعلوم یعنی توقف امن.
- Hookdeck خارج از محدوده؛ Bale آرشیو؛ پروژه Sasan جداست.

## اقدام بعدی
مسیر رسمی رفع بن‌بست required check را پیدا کن: Pullfrog app فقط workflow را روی default branch اجرا می‌کند، درحالی‌که pullfrog و guard هر دو required هستند و main هنوز STATE منقضی دارد. بدون bypass یا حذف check، راهی برای عبور Pullfrog از گیت اسناد main و ثبت status موفق پیدا کن؛ سپس PR #157 را با head ثابت و هر دو check سبز بررسی کن. تا آن زمان Issue #149 را برای provider اجرا نکن.

## معیار تکمیل
1. پنج سند از snapshot واحد، تاریخ معتبر، markerهای validator و بودجه رعایت شوند.
2. prompt mention در هر provider به‌درستی عبور کند؛ fallback chain مطابق تصمیم ثبت‌شده باشد.
3. PR checks سبز و head ثابت؛ بدون دور زدن قواعد.
4. آزمون Issue #149 فقط در صورت عبور گیت‌ها و بدون هزینه/secret افشا شود؛ label واقعی با read-back تأیید شود.
5. no secret access, no billing, no PAPER, no trade.
