# دفتر کنترل و برنامه‌ریزی پروژه Price_bot

> نسخه اجرایی؛ تاریخ بازبینی: 2026-12-30 UTC. نسخه‌های کامل تاریخی در docs/history محفوظ‌اند.

## 0. تصمیم و اولویت مالک
- اولویت: تکمیل مدیر GitHub کم‌کدنویسی و Pullfrog؛ سپس ارزیابی مستقل قابلیت‌ها.
- مالک صریحاً محدوده Pullfrog را به بازبینی PR، برچسب‌گذاری Issue و اصلاح CI گسترش داده است؛ این اختیار فقط برای وظایف صریح و تأییدشده در اجرای دستی است.
- Pullfrog حق تأیید PR، ادغام به main، تغییر Ruleset/branch protection، secret/credential، permission، billing یا تنظیمات حساب را ندارد.
- push فقط restricted و shell همواره disabled؛ هیچ workflow trigger یا permission جدیدی بدون تصمیم جداگانه اضافه نشود.
- Providerها: Groq primary؛ Z.ai fallback؛ Nabeghe فقط manual. هیچ Router، paid fallback، billing، خرید یا auto-reload. quota نامعلوم/تمام، 402/429 یا credential error یعنی توقف امن.
- رایگان‌بودن اعلام‌شده، سهمیه یا هزینه جاری را اثبات نمی‌کند؛ هیچ secret خوانده، چاپ یا تغییر داده نشود.
- Hookdeck خارج از محدوده؛ Bale آرشیو؛ پروژه Sasan Mehregan Media جدا از Price_bot.

## 1) مأموریت
پژوهش و PAPER قابل ممیزی برای Aster، Hyperliquid، KuCoin و Wallex؛ فقط سبد متناظر با رژیم جاری فعال باشد. سودآوری یا آمادگی live بدون شواهد مستقل ادعا نشود.

## 2) قوانین غیرقابل‌مذاکره
1. PAPER ONLY؛ هیچ معامله واقعی، سفارش، برداشت، انتقال وجه یا تغییر مجوز حساب صرافی مجاز نیست.
2. هیچ Secret، credential، token یا کلید حساب خوانده/چاپ/تغییر داده نشود.
3. خرید، billing، اشتراک، پرداخت خودکار، Router و paid fallback ممنوع.
4. سهمیه نامعلوم/تمام، 402، 429، credential error یا billing prompt یعنی توقف امن؛ retry پولی ممنوع.
5. هر اقدام مهم پیش‌ثبت و پس‌ثبت در reports/control_center/action_ledger.md داشته باشد.
6. پنج سند کامل از یک snapshot خوانده شوند؛ سند مفقود، ناقص، متناقض یا بیش‌ازبودجه یعنی fail-closed.
7. تغییرات در شاخه مستقل و PR؛ بدون force push یا بازنویسی تاریخچه.
8. CI سبز یا پیام bot به‌تنهایی اثبات review فنی، inference موفق یا هزینه صفر نیست.
9. Pullfrog فقط review PR، Issue labeling و CI fixing در اجرای دستیِ دارای تأیید مالک؛ هیچ merge/approval یا تغییر تنظیمات مخزن.
10. فقط سبد رژیم جاری فعال باشد؛ سبد چنداستراتژی باید تحت کنترل ریسک و اعتبارسنجی باشد.

## 3. پنج سند اجباری و بودجه
- PROJECT_CONTROL.md؛ PROJECT_PLAN.md؛ docs/STATE.md؛ docs/PLAN.md؛ docs/CURRENT_TASK.md.
- هر پنج سند باید کامل خوانده شوند؛ بدون truncate، حدس یا ترکیب fingerprint از snapshotهای مختلف.
- بودجه prompt کل: هدف 18,000 و سقف 20,000 توکن. STATE حداکثر 4,000 کاراکتر و 50 خط؛ PLAN حداکثر 4,500؛ CURRENT_TASK حداکثر 5,500.
- نسخه‌های کامل قبلی در docs/history نگهداری می‌شوند.

## 4. مسیر بازیابی و کنترل تغییر
1. ledger پیشینی، شاخه مستقل، snapshot و پنج fingerprint.
2. رفع تعارض‌ها و همگام‌سازی STATE/CURRENT_TASK؛ read-back و fingerprint نهایی.
3. تغییر workflow فقط برای عبور کنترل‌شده prompt؛ push restricted و shell disabled ثابت بمانند.
4. PR مستقل، diff review و CI؛ هیچ merge بدون تأیید صریح مالک.
5. پس از ادغام مجاز، پنج سند از main دوباره خوانده و ledger تکمیل شود.
6. تغییر snapshot، شکست check، سند نامعتبر یا ابهام در مجوز یعنی توقف امن.

## 5. وضعیت کنترل‌شده
- PR #153 با merge commit 461ed4a65af011823e95311cfda2fd26b650af6c ادغام شده است.
- Workflow فعلی prompt ثابت read-only را به هر سه provider می‌دهد؛ این PR مسیر عبور task دستیِ مالک را اصلاح می‌کند.
- workflow_dispatch تنها trigger موجود باقی می‌ماند؛ issue_comment و pull_request trigger اضافه نمی‌شوند.
- وضعیت Ruleset/required checks فقط با read-back مستقیم معتبر است؛ هیچ bypass مجاز نیست.

## 6) برنامه بازگشت به ابزارمحوری
- اولویت ابزار آماده/GitHub-native و کم‌کدنویسی؛ تغییر کد فقط برای شکاف اثبات‌شده.
- T1 ممیزی ابزارهای data/research/regime/validation/portfolio/execution/monitoring؛ T2 بررسی هزینه و مجوز؛ T3 داده عمومی read-only؛ T4 benchmark؛ T5 سبد و ریسک؛ T6 تا T8 فقط PAPER و اعتبارسنجی مستقل.
- Provider: Groq primary، Z.ai fallback، Nabeghe manual؛ Gemini CLI به‌علت نبود API key کنار گذاشته شده است.
- Hookdeck خارج از محدوده و Bale آرشیو است. هیچ سرویس پولی یا مسیر پرداخت فعال نشود.

## 7) قالب اجباری دفتر اقدامات
هر رکورد شامل شناسه، زمان UTC، عامل، اقدام، هدف/علت، مجوز، محدوده، ریسک، snapshot، پنج fingerprint، وضعیت، نتیجه، شواهد، commit/PR/run و اقدام بعدی باشد. پیش‌ثبت قبل از تغییر و پس‌ثبت پس از read-back الزامی است.
