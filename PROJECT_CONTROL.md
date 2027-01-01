# دفتر کنترل و برنامه‌ریزی پروژه Price_bot

> نسخه اجرایی؛ نسخه کامل تاریخی در docs/history محفوظ است.
> آخرین بازبینی: 2027-01-01 UTC.

## 0. تصمیم و اولویت مالک
- اولویت: تکمیل مدیر GitHub کم‌کدنویسی و Pullfrog؛ سپس ارزیابی مستقل Issue Triage و CI Fixer.
- ابزار آماده/GitHub-native مقدم بر کدنویسی اختصاصی است.
- دستور صریح مالک در 2027-01-01، بازیابی اسناد و تکمیل اصلاحات Pullfrog مطابق گزارش انتقال 2026-12-31 را مجاز می‌کند.
- ادغام فقط پس از بررسی diff، head ثابت و موفقیت تمام checks؛ هیچ rule/check دور زده نشود.
- Pullfrog فقط در محدوده review/context؛ push فقط restricted و shell همواره disabled.
- Providerها: Z.ai primary؛ Groq fallback؛ Nabeghe فقط انتخاب دستی. این ترتیب بر اساس اجرای #67 است که Z.ai موفق و Groq ناموفق بود؛ این ترتیب تضمین سهمیه یا هزینه صفر نیست.
- Router، paid fallback، billing، خرید، اشتراک و auto-reload ممنوع؛ خطای 402/429/quota/credential یا هزینه نامعلوم یعنی توقف امن.
- هیچ secret/credential خوانده، چاپ یا تغییر داده نشود؛ Hookdeck خارج از محدوده؛ Bale آرشیو؛ پروژه Sasan Mehregan Media جداست.

## 1) مأموریت
پژوهش و PAPER قابل ممیزی برای Aster، Hyperliquid، KuCoin و Wallex؛ فقط سبد متناظر با رژیم جاری فعال باشد. سودآوری یا آمادگی live بدون شواهد مستقل ادعا نشود.

## 2) قوانین غیرقابل‌مذاکره
1. PAPER ONLY؛ هیچ معامله واقعی مجاز نیست؛ بدون سفارش واقعی، برداشت، انتقال وجه یا تغییر مجوز حساب صرافی.
2. هیچ Secret، credential، token یا کلید حساب خوانده/چاپ/تغییر داده نشود.
3. خرید، billing، اشتراک، پرداخت خودکار، Router و paid fallback ممنوع.
4. سهمیه نامعلوم/تمام، 402، 429، credential error یا billing prompt یعنی توقف امن؛ retry پولی ممنوع.
5. هر اقدام مهم پیش‌ثبت و پس‌ثبت در reports/control_center/action_ledger.md داشته باشد.
6. پنج سند کامل از یک snapshot خوانده شوند؛ fingerprintها از همان snapshot باشند. سند مفقود، ناقص، متناقض یا بیش‌ازبودجه یعنی fail-closed.
7. تغییرات در شاخه مستقل و PR؛ بدون force push یا بازنویسی تاریخچه.
8. CI سبز یا پیام bot به‌تنهایی اثبات review فنی، inference موفق یا هزینه صفر نیست.
9. در مسیر بازیابی مستندات، workflow اجرایی، provider call و PAPER اجرا نشود.
10. فقط سبد رژیم جاری فعال باشد؛ سبد چنداستراتژی باید تحت کنترل ریسک و اعتبارسنجی باشد.

## 3) پنج سند اجباری و بودجه
- PROJECT_CONTROL.md؛ PROJECT_PLAN.md؛ docs/STATE.md؛ docs/PLAN.md؛ docs/CURRENT_TASK.md.
- هر پنج سند کامل خوانده شوند؛ بدون truncate، حدس یا ترکیب fingerprint از snapshotهای مختلف.
- بودجه prompt کل: هدف 18,000 و سقف 20,000 توکن. STATE حداکثر 4,000 کاراکتر و 50 خط؛ PLAN حداکثر 4,500؛ CURRENT_TASK حداکثر 5,500 و دقیقاً یک کار جاری/یک اقدام بعدی.
- نسخه‌های کامل قبلی در docs/history نگهداری می‌شوند و خلاصه اجرایی مرجع جاری است.

## 4) مسیر بازیابی و کنترل تغییر
1. ledger پیشینی، شاخه مستقل، snapshot و پنج fingerprint.
2. حفظ نسخه کامل اسناد بزرگ در docs/history؛ خلاصه‌سازی بدون حذف تاریخچه.
3. رفع تعارض‌ها و همگام‌سازی STATE/CURRENT_TASK؛ read-back و fingerprint نهایی.
4. ایجاد PR مستنداتی؛ CI غیرعملیاتی و بررسی diff.
5. پس از ادغام مجاز، پنج سند از main دوباره خوانده و ledger تکمیل شود.
6. تغییر snapshot، شکست check، سند نامعتبر یا ابهام در مجوز یعنی توقف امن.

## 5) وضعیت کنترل‌شده
- PR #146 شامل Guard و Pullfrog workflow ادغام شده است؛ طبق read-back قبلی Ruleset main، checkهای pullfrog و guard الزامی‌اند و push محدود باقی می‌ماند.
- PR #153 آخرین PR ادغام‌شده در snapshot مبناست؛ merge commit برابر 461ed4a65af011823e95311cfda2fd26b650af6c.
- اجرای Pullfrog #67 روی PR #153 ظاهراً success شد، اما خروجی موفق از Z.ai با glm-4.7-flash بود؛ Groq با شناسه مدل groq/compound و HTTP 404 شکست خورد. این موفقیت، بازبینی فنی کد یا هزینه صفر را ثابت نمی‌کند.
- اصلاح provider/prompt در شاخه مستقل جاری است؛ تا ادغام و read-back، وضعیت جدید روی main فعال محسوب نشود.

## 6) برنامه بازگشت به ابزارمحوری
- اولویت ابزار آماده/GitHub-native و کم‌کدنویسی؛ تغییر کد فقط برای شکاف اثبات‌شده.
- T1 ممیزی ابزارهای data/research/regime/validation/portfolio/execution/monitoring؛ T2 بررسی هزینه و مجوز؛ T3 داده عمومی read-only؛ T4 benchmark؛ T5 سبد و ریسک؛ T6 تا T8 فقط PAPER و اعتبارسنجی مستقل.
- Providerها: Z.ai primary با مدل glm-4.7-flash؛ Groq fallback با مدل llama-3.3-70b-versatile فقط پس از اصلاح/کنترل اندازه prompt؛ Nabeghe manual only. در صورت خطای quota/429/402/credential یا هزینه نامعلوم، توقف امن.
- Gemini CLI به‌علت نبود API key کنار گذاشته شده است. Hookdeck خارج از محدوده و Bale آرشیو است. هیچ سرویس پولی یا مسیر پرداخت فعال نشود.

## 7) قالب اجباری دفتر اقدامات
هر رکورد در reports/control_center/action_ledger.md باید شامل شناسه، زمان UTC، عامل، اقدام، هدف/علت، مجوز، محدوده، ریسک، snapshot، پنج fingerprint، وضعیت، نتیجه، شواهد، commit/PR/run و اقدام بعدی باشد. پیش‌ثبت قبل از تغییر و پس‌ثبت پس از read-back الزامی است؛ خطا و توقف نیز ثبت شوند.
