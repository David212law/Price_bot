# دفتر کنترل و برنامه‌ریزی پروژه Price_bot

> نسخه اجرایی فشرده؛ نسخه کامل پیشین در docs/history/PROJECT_CONTROL_2026-12-28_PRE_RECOVERY.md محفوظ است.
> آخرین بازبینی: 2026-12-28 UTC.

## 0. تصمیم و اولویت مالک
- اولویت: تکمیل مدیر GitHub کم‌کدنویسی و Pullfrog؛ سپس ارزیابی مستقل Issue Triage و CI Fixer.
- ابزار آماده/GitHub-native مقدم بر کدنویسی اختصاصی است.
- دستور جاری مالک، بازیابی مستندات و تکمیل کنترل‌شده PR مرتبط را مجاز می‌کند؛ اقدامات خارج از این محدوده مجوز جداگانه می‌خواهند.
- ادغام فقط با مجوز صریح مالک، head ثابت، diff بررسی‌شده و تمام checks سبز؛ هیچ rule/check دور زده نشود.
- Pullfrog فقط در محدوده review/context؛ push فقط restricted و shell همواره disabled.
- Providerها: Z.ai، Groq و Nabeghe. Z.ai primary (`glm-4.7-flash`)، Groq fallback (`llama-3.3-70b-versatile`)، Nabeghe manual-only. رایگان‌بودن اعلام‌شده، سهمیه یا هزینه جاری را اثبات نمی‌کند. Router، paid fallback، billing، خرید، اشتراک و auto-reload ممنوع؛ خطای 402/429/quota/credential یعنی توقف امن.
- Pullfrog auto order: Z.ai `glm-4.7-flash` primary؛ Groq `llama-3.3-70b-versatile` فقط fallback پس از شکست Z.ai؛ Nabeghe فقط انتخاب دستی. خطای 429/overload/quota/credential یعنی توقف امن؛ هیچ پرداخت/Router/paid fallback مجاز نیست. هیچ secret/credential خوانده، چاپ یا تغییر داده نشود.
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
9. در مسیر بازیابی مستندات، workflow اجرایی، provider call و PAPER اجرا نشود.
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
4. ایجاد PR مستنداتی؛ CI غیرعملیاتی و بررسی diff.
5. پس از ادغام مجاز، پنج سند از main دوباره خوانده و ledger تکمیل شود.
6. تغییر snapshot، شکست check، سند نامعتبر یا ابهام در مجوز یعنی توقف امن.

## 5. وضعیت کنترل‌شده
- PR #153 با merge commit `461ed4a65af011823e95311cfda2fd26b650af6c` ادغام شد؛ مدل `groq/compound` در اجرای گزارش‌شده 404 داد.
- اجرای #67 طبق گزارش مالک با Z.ai `glm-4.7-flash` موفق شد؛ این شاهد Groq را تأیید نمی‌کند.
- validator فعلی `docs/PLAN.md` فقط وجود marker متنی `T1` را لازم دارد؛ heading مستقل `## T1` الزام نیست.
- Pullfrog همچنان در محدوده review/context است؛ Issue labeling تا تعیین مجوز نوشتن محدود و تأییدشده، خارج از مجوز workflow فعلی است.
- وضعیت Ruleset فقط با read-back مستقیم معتبر است؛ هیچ bypass یا جعل check مجاز نیست.

## 6) برنامه بازگشت به ابزارمحوری
- اولویت ابزار آماده/GitHub-native و کم‌کدنویسی؛ تغییر کد فقط برای شکاف اثبات‌شده.
- T1 ممیزی ابزارهای data/research/regime/validation/portfolio/execution/monitoring؛ T2 بررسی هزینه و مجوز؛ T3 داده عمومی read-only؛ T4 benchmark؛ T5 سبد و ریسک؛ T6 تا T8 فقط PAPER و اعتبارسنجی مستقل.
- Provider auto fallback فقط Groq سپس Nabeghe؛ Z.ai دستی. Gemini CLI به‌علت نبود API key کنار گذاشته شده است.
- Hookdeck خارج از محدوده و Bale آرشیو است. هیچ سرویس پولی یا مسیر پرداخت فعال نشود.

## 7) قالب اجباری دفتر اقدامات
هر رکورد در reports/control_center/action_ledger.md باید شامل شناسه، زمان UTC، عامل، اقدام، هدف/علت، مجوز، محدوده، ریسک، snapshot، پنج fingerprint، وضعیت، نتیجه، شواهد، commit/PR/run و اقدام بعدی باشد. پیش‌ثبت قبل از تغییر و پس‌ثبت پس از read-back الزامی است؛ خطا و توقف نیز ثبت شوند.
