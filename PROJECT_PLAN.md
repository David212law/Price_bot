# دفتر اهداف و برنامه اجرایی Price_bot

> نسخه اجرایی فشرده؛ متن کامل برنامه پیشین در docs/history/PROJECT_PLAN_2026-12-28_PRE_RECOVERY.md محفوظ است.
> آخرین بازبینی: 2026-12-28 UTC.

## 1) مأموریت پروژه
ساخت سامانه پژوهش و PAPER قابل ممیزی برای Aster، Hyperliquid، KuCoin و Wallex؛ داده معتبر، تشخیص رژیم، کشف و اعتبارسنجی سبد چنداستراتژی و شبیه‌سازی واقع‌گرایانه هزینه/اجرا. سودآوری هدف پژوهشی است، نه تضمین.

## 2) اصول طراحی و تصمیم‌های قطعی
- ابزارهای مستقل و آماده مقدم بر کد اختصاصی؛ کدنویسی فقط برای شکاف اثبات‌شده و با مجوز.
- برای هر رژیم چند استراتژی واجد شرایط می‌توان در یک سبد کنترل‌شده داشت؛ فقط سبد رژیم جاری فعال است.
- نبود سبد واجد شرایط یعنی عدم معامله.
- PAPER ONLY؛ هیچ live trading، سفارش واقعی، برداشت، انتقال وجه یا تغییر دسترسی حساب.
- همه نتایج باید قابل بازتولید، دارای timestamp، منبع، فرض و log باشند.
- ریسک و exposure در سطح portfolio کنترل شود؛ هیچ ادعای سودآوری پایدار یا live-readiness بدون OOS و PAPER طولانی‌مدت مستقل پذیرفته نیست.

## 3. اهداف و معیارهای پذیرش
1. حاکمیت: هر اقدام با برنامه، مجوز، ریسک و دفتر اقدامات تطبیق داشته باشد.
2. داده: پوشش جداگانه چهار venue و spot/perpetual؛ freshness، schema، gaps، duplicates و outliers ثبت شوند.
3. رژیم: bullish/bearish/ranging با hysteresis/cooldown و کنترل انتقال.
4. سبد: کشف/غربال چنداستراتژی، کنترل correlation/overlap/exposure و انتخاب فقط سبد رژیم جاری.
5. اعتبارسنجی: train/validation/untouched test، walk-forward، ضد leakage/data snooping و اصلاح multiple testing.
6. اجرا: PAPER event-driven با fee، spread، slippage، funding، liquidity، impact، partial fills، rejects و latency.
7. گزارش: نتایج جداگانه venue/market/regime با baseline و عدم‌قطعیت.

## 4. نقشه راه
- T1: ممیزی ابزارهای مستقل برای data/research/regime/validation/portfolio/execution/monitoring.
- T2: بررسی پلن، مجوز و هزینه؛ خرید پیش‌فرض ممنوع.
- T3: اتصال عمومی read-only چهار venue؛ freshness/schema/gaps و cross-check.
- T4: ارزیابی تکرارپذیر ابزارهای research/backtest/regime.
- T5: portfolio/risk و سبد چنداستراتژی رژیم‌محور.
- T6: PAPER event-driven با مدل کامل هزینه.
- T7: چرخه PAPER جداگانه برای هر venue و market type.
- T8: OOS/holdout و پایش بلندمدت؛ بدون شواهد مستقل، live-readiness رد است.

## 5. مدیر و Pullfrog
- اولویت جاری: مدیر GitHub کم‌کدنویسی برای PR review، سپس Issue triage و CI Fixer در ارزیابی‌های مستقل.
- Pullfrog فقط در محدوده review/context؛ Guard باید مسیرهای محافظت‌شده را برای عامل مسدود کند.
- Push در صورت تأیید PR فقط restricted؛ shell همیشه disabled.
- زنجیره auto فعلی main: Groq → Nabeghe. PR #147 پیشنهاد می‌کند Z.ai پس از شکست هر دو fallback سوم باشد؛ بدون Router/billing/paid fallback/auto-reload.
- خطای quota، 402/429، credential یا billing یعنی توقف امن. رایگان‌بودن اعلام‌شده، موجودی واقعی سهمیه را ثابت نمی‌کند.

## 6. معیار توقف امن
ابزار آماده/میزبانی‌شده و قابل استفاده از Android در اولویت است؛ هیچ نصب، خرید یا اتصال حساب بدون مجوز جداگانه. داده عمومی/read-only مقدم است؛ هیچ API key حساب صرافی لازم یا مجاز نیست. کمبود مدرک، هزینه نامعلوم، داده stale، quota نامعلوم یا مجوز مبهم یعنی OPEN/STOPPED، نه PASS.

## 7. وضعیت و تغییر برنامه
- PR #143 بازیابی مستندات و PR #145 اصلاح validator را ادغام کردند.
- PR #146 در 2026-12-28 با squash ادغام شد؛ commit نهایی bc88401d03c1235982e5bc65efdf8512f5b216bc.
- Ruleset فعال main دو required check با نام‌های pullfrog و guard دارد؛ هر دو روی PR #146 موفق شدند.
- اجرای دستی Pullfrog run 52328801981: Groq و Nabeghe موفق، Z.ai skipped. این نتیجه سهمیه/هزینه آینده را تضمین نمی‌کند.
- PR #144 بنا به تأیید مالک بسته شد و ادغام نشده است؛ PR #142 نیز superseded است.
- PR #147 باز است؛ اجرای دستی run 52334345293 در گیت نهایی شکست خورد، چون هیچ provider موفق گزارش نشد. علت دقیق خطای Groq و Nabeghe و وضعیت اجرای Z.ai هنوز نیازمند بررسی log است؛ موفقیت fallback سوم اثبات نشده است.
- تغییرات PR #147 تا زمان ادغام روی main فعال نیستند. هیچ ادغام بدون مجوز صریح و checks سبز مجاز نیست.
- بازبینی فنی مستقل کد، Issue Triage و CI Fixer هنوز اثبات نشده و OPEN می‌مانند.
