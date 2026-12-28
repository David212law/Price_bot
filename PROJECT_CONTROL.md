# دفتر کنترل و برنامه‌ریزی پروژه Price_bot

> نسخه اجرایی فشرده. نسخه کامل پیشین بدون حذف در docs/history/PROJECT_CONTROL_2026-12-28_PRE_RECOVERY.md محفوظ است.
> آخرین بازبینی: 2026-12-28 UTC.

## 0. تصمیم و اولویت مالک
- اولویت: تکمیل مدیر GitHub کم‌کدنویسی و Pullfrog برای PR review؛ سپس ارزیابی جداگانه Issue Triage و CI Fixer.
- ابزار آماده/GitHub-native مقدم بر کدنویسی اختصاصی است.
- دستور جاری مالک، بازیابی مستندات و تکمیل کنترل‌شده PR مرتبط را مجاز می‌کند؛ اقدامات خارج از این محدوده مجوز جداگانه می‌خواهند.
- ادغام به main فقط با مجوز صریح مالک، head ثابت، بررسی diff، همه checks سبز و کنترل کامل پنج سند مجاز است؛ هیچ rule/check دور زده نشود.
- Pullfrog فقط در محدوده read-only review/context؛ push فقط restricted در مسیرهای مجاز و shell همواره disabled.
- Providerها: Groq، Nabeghe و Z.ai. مالک رایگان‌بودن را اعلام کرده، اما این اعلام موجودی یا هزینه واقعی حساب را ثابت نمی‌کند. Router، paid fallback، billing، خرید، اشتراک و auto-reload ممنوع؛ خطای 402/429/quota/credential/billing یعنی توقف امن.
- Z.ai در auto fallback فعال نشود؛ فقط انتخاب دستی. هیچ secret/credential خوانده، چاپ یا تغییر داده نشود.
- Hookdeck خارج از محدوده؛ Bale آرشیو و غیرفعال؛ پروژه Sasan Mehregan Media جدا از Price_bot.

## 1. مأموریت
پژوهش و PAPER قابل ممیزی برای Aster، Hyperliquid، KuCoin و Wallex؛ فقط سبد متناظر با رژیم جاری فعال باشد. سودآوری یا آمادگی live بدون شواهد مستقل ادعا نشود.

## 2. قواعد غیرقابل‌مذاکره
1. PAPER ONLY؛ بدون سفارش واقعی، برداشت، انتقال وجه یا تغییر مجوز حساب صرافی.
2. هیچ Secret، credential، token یا کلید حساب خوانده/چاپ/تغییر داده نشود.
3. خرید، billing، اشتراک، کارت، پرداخت خودکار، Router و paid fallback ممنوع.
4. سهمیه نامعلوم/تمام، 402، 429، credential error یا billing prompt یعنی توقف امن؛ retry پولی ممنوع.
5. هر اقدام مهم پیش‌ثبت و پس‌ثبت در reports/control_center/action_ledger.md داشته باشد.
6. پنج سند از یک snapshot کامل خوانده شوند؛ fingerprintها از همان snapshot باشند. سند مفقود، ناقص، متناقض یا بیش‌ازبودجه یعنی fail-closed برای اقدام متأثر.
7. تغییرات در شاخه مستقل و PR؛ بدون force push یا بازنویسی تاریخچه.
8. CI سبز یا پیام bot به‌تنهایی اثبات review فنی، inference موفق یا هزینه صفر نیست.
9. در مسیر بازیابی مستندات هیچ workflow اجرایی، provider call یا PAPER اجرا نشود.

## 3. پنج سند اجباری و بودجه
- PROJECT_CONTROL.md؛ PROJECT_PLAN.md؛ docs/STATE.md؛ docs/PLAN.md؛ docs/CURRENT_TASK.md.
- هر پنج سند باید کامل خوانده شوند؛ بدون truncate، حدس یا ترکیب fingerprint از snapshotهای مختلف.
- بودجه prompt کل: هدف 18,000 و سقف 20,000 توکن. حدود فایل: STATE حداکثر 4,000 کاراکتر؛ PLAN حداکثر 4,500؛ CURRENT_TASK حداکثر 5,500؛ STATE حداکثر 50 خط؛ CURRENT_TASK دقیقاً یک کار و یک اقدام بعدی.
- تاریخچه کامل در docs/history نگهداری می‌شود و دستور اجرایی فعال محسوب نمی‌شود؛ خلاصه اجرایی حاضر مرجع جاری است.

## 4. مسیر بازیابی و کنترل تغییر
1. دستور مالک برای اصلاح مستندات: ledger پیشینی، شاخه مستقل، snapshot و پنج fingerprint.
2. حفظ نسخه کامل اسناد بزرگ در docs/history؛ خلاصه‌سازی بدون حذف تاریخچه.
3. رفع تعارض‌ها و همگام‌سازی STATE/CURRENT_TASK؛ read-back و fingerprint نهایی.
4. ایجاد PR مستنداتی؛ CI غیرعملیاتی و بررسی diff.
5. پس از ادغام مجاز، پنج سند از main دوباره خوانده و ledger تکمیل شود.
6. تغییر snapshot، شکست check، سند نامعتبر یا ابهام در مجوز یعنی توقف امن.

## 5. وضعیت Pullfrog و Guard — 2026-12-28
- PR #143 بازیابی مستندات با موفقیت ادغام شد؛ merge commit: `c52d3505a596684ce904f20e3b26b10f8e19d578`. پنج سند از همین snapshot بازخوانی و در بودجه تأیید شدند.
- PR #142 به‌علت عقب‌ماندگی از main و داشتن تغییرات مستنداتی قدیمی، برای ادغام کنار گذاشته شد؛ تغییرات اجرایی آن در PR جدید #144 بازسازی می‌شوند.
- PR #144 روی شاخه `feat/guard-restricted-main-20261228` فقط workflowهای Guard و Pullfrog را همراه با همگام‌سازی اسناد/دفتر تغییر می‌دهد.
- Guard مسیرهای پنج سند اجباری، action ledger، تاریخچه، اسکریپت‌های کنترل، تنظیم Pullfrog، archive و پروژه مستقل Sasan Mehregan Media را برای PRهای Pullfrog محافظت می‌کند.
- در Pullfrog، هر سه provider مقدار `push: restricted` و `shell: disabled` دارند؛ auto فقط Groq → Nabeghe است؛ Z.ai فقط با انتخاب دستی اجرا می‌شود.
- Ruleset فعال main (ID `30702888`) در حال حاضر فقط `pullfrog` را required می‌کند؛ مالک موقتاً `guard` را برداشته است تا PR بازیابی مستندات ادغام شود. پس از موفقیت checkهای PR #144، الزام `guard` باید پیش از ادغام دوباره فعال شود.
- تا ادغام PR #144، Guard و push restricted روی main فعال محسوب نمی‌شوند. ادغام فقط با head ثابت و هر دو check سبز مجاز است.
- shell همواره disabled؛ بدون secret/credential read/write، billing، paid fallback، PAPER یا معامله واقعی.

## 6. دفتر اقدامات
دفتر append-only: reports/control_center/action_ledger.md. هر رکورد شامل زمان، عامل، هدف، علت، محدوده، مجوز، ریسک، snapshot، پنج fingerprint، نتیجه، شواهد، commit/PR/run و اقدام بعدی است. خطا و توقف نیز ثبت می‌شوند.

## 7. مرجع تاریخچه
نسخه کامل قبلی در docs/history/PROJECT_CONTROL_2026-12-28_PRE_RECOVERY.md محفوظ است. تاریخچه اقدامات/تصمیم‌ها پاک یا بازنویسی نشده‌اند؛ قواعد اجرایی این سند و تصمیم جدید مالک مقدم‌اند، مگر دستور صریح جدیدتری ثبت شود.
