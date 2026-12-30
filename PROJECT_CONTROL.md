# دفتر کنترل و برنامه‌ریزی پروژه Price_bot

> نسخه اجرایی فشرده؛ نسخه کامل پیشین در docs/history/PROJECT_CONTROL_2026-12-28_PRE_RECOVERY.md محفوظ است.
> آخرین بازبینی: 2026-12-30 UTC.

## 0. تصمیم و اولویت مالک
- اولویت: تکمیل مدیر GitHub کم‌کدنویسی و Pullfrog؛ سپس ارزیابی مستقل Issue Triage و CI Fixer.
- ابزار آماده/GitHub-native مقدم بر کدنویسی اختصاصی است.
- دستور جاری مالک: رفع تعارض اسناد، اصلاح Prompt منشن Pullfrog، ثبت شواهد و تکمیل PR/CI؛ ادغام فقط پس از بررسی diff و عبور همه checks، بدون bypass.
- Pullfrog: Groq با مدل groq/compound مدل اصلی؛ Z.ai مدل glm-4.7-flash fallback؛ Nabeghe فقط دستی و با سهمیه رایگان فعلاً ناموجود.
- push فقط restricted و shell همواره disabled؛ این دو کنترل تغییرناپذیرند.
- هیچ Secret/credential خوانده، چاپ یا تغییر داده نشود. Router، paid fallback، billing، خرید، اشتراک و auto-reload ممنوع؛ خطای 402/429/quota/credential یعنی توقف امن.
- Hookdeck خارج از محدوده؛ Bale آرشیو؛ پروژه Sasan Mehregan Media جدا از Price_bot.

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
9. تغییر workflow فقط برای اصلاح اثبات‌شده Prompt؛ provider call یا PAPER آزمایشی خارج از این PR ممنوع.
10. فقط سبد رژیم جاری فعال باشد؛ سبد چنداستراتژی باید تحت کنترل ریسک و اعتبارسنجی باشد.

## 3. پنج سند اجباری و بودجه
- PROJECT_CONTROL.md؛ PROJECT_PLAN.md؛ docs/STATE.md؛ docs/PLAN.md؛ docs/CURRENT_TASK.md.
- هر پنج سند باید کامل خوانده شوند؛ بدون truncate، حدس یا ترکیب fingerprint از snapshotهای مختلف.
- بودجه prompt کل: هدف 18,000 و سقف 20,000 توکن. STATE حداکثر 4,000 کاراکتر و 50 خط؛ PLAN حداکثر 4,500؛ CURRENT_TASK حداکثر 5,500 و دقیقاً یک کار جاری/یک اقدام بعدی.
- نسخه‌های کامل قبلی در docs/history نگهداری می‌شوند و خلاصه اجرایی مرجع جاری است.

## 4. مسیر بازیابی و کنترل تغییر
1. ledger پیشینی، شاخه مستقل، snapshot و پنج fingerprint.
2. حفظ نسخه کامل اسناد بزرگ در docs/history؛ خلاصه‌سازی بدون حذف تاریخچه.
3. رفع تعارض‌ها و همگام‌سازی STATE/CURRENT_TASK؛ read-back و fingerprint نهایی.
4. ایجاد PR، CI و بررسی diff؛ هیچ required check دور زده نشود.
5. پس از ادغام مجاز، پنج سند از main دوباره خوانده و ledger تکمیل شود.
6. تغییر snapshot، شکست check، سند نامعتبر یا ابهام در مجوز یعنی توقف امن.

## 5. وضعیت کنترل‌شده
- PR #153 با merge commit 461ed4a65af011823e95311cfda2fd26b650af6c در main ادغام شد؛ مدل Groq در workflow برابر groq/compound است.
- گزارش مالک از Pullfrog run #67: اجرای موفق 4m44s و کشف ناسازگاری مرتبط با T1 در docs/PLAN.md؛ این نتیجه به‌عنوان گزارش مالک ثبت می‌شود، نه جایگزین لاگ مستقل GitHub.
- شواهد GitHub در PR #153: کامنت Pullfrog به اجرای لغوشده run 52610240847 اشاره دارد؛ بنابراین این run به‌تنهایی موفقیت inference را اثبات نمی‌کند.
- بررسی کد فعلی scripts/project_control.py نشان می‌دهد validator وجود رشته T1 را می‌سنجد، نه regex مستقل ^## T1؛ docs/PLAN.md فعلی رشته T1 را دارد. تا مشاهده log دقیق شکست، heading اضافی تحمیل نشود.
- Issue #149: کامنت منشن قبلی موجود است، اما run 52359489668 در Final gate شکست خورد؛ برچسب‌گذاری موفق هنوز اثبات نشده است.
- اصلاح Prompt منشن در PR مستقل انجام می‌شود؛ پس از CI و merge مجاز، آزمون Issue #149 انجام و نتیجه ثبت شود.
- قواعد محافظ: push restricted؛ shell disabled؛ Groq primary؛ Z.ai fallback؛ Nabeghe manual only. هیچ bypass، secret access، billing، PAPER یا معامله مجاز نیست.

## 6) برنامه بازگشت به ابزارمحوری
- اولویت ابزار آماده/GitHub-native و کم‌کدنویسی؛ تغییر کد فقط برای شکاف اثبات‌شده.
- T1 ممیزی ابزارهای data/research/regime/validation/portfolio/execution/monitoring؛ T2 بررسی هزینه و مجوز؛ T3 داده عمومی read-only؛ T4 benchmark؛ T5 سبد و ریسک؛ T6 تا T8 فقط PAPER و اعتبارسنجی مستقل.
- Provider auto fallback: Groq سپس Z.ai؛ Nabeghe فقط دستی. Gemini CLI به‌علت نبود API key کنار گذاشته شده است.
- Hookdeck خارج از محدوده و Bale آرشیو است. هیچ سرویس پولی یا مسیر پرداخت فعال نشود.

## 7) قالب اجباری دفتر اقدامات
هر رکورد در reports/control_center/action_ledger.md باید شامل شناسه، زمان UTC، عامل، اقدام، هدف/علت، مجوز، محدوده، ریسک، snapshot، پنج fingerprint، وضعیت، نتیجه، شواهد، commit/PR/run و اقدام بعدی باشد. پیش‌ثبت قبل از تغییر و پس‌ثبت پس از read-back الزامی است؛ خطا و توقف نیز ثبت شوند.
