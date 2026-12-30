# دفتر اهداف و برنامه اجرایی Price_bot

> نسخه اجرایی فشرده؛ متن کامل برنامه پیشین در docs/history/PROJECT_PLAN_2026-12-28_PRE_RECOVERY.md محفوظ است.
> آخرین بازبینی: 2026-12-30 UTC.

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
- اولویت جاری: Pullfrog برای PR review و Issue triage؛ CI Fixer فقط در محدوده محافظت‌شده و با شواهد مستقل.
- مدل اصلی Groq: openai/gpt-oss-120b؛ Z.ai glm-4.7-flash fallback؛ Nabeghe فقط دستی و سهمیه رایگان فعلاً تمام‌شده طبق گزارش مالک. groq/compound در 2026-09-21 بازنشسته شده است.
- Prompt منشن باید متن درخواست واقعی را به provider برساند؛ Prompt ثابت read-only فقط برای اجرای دستی/PR context fallback است.
- push فقط restricted؛ shell همیشه disabled؛ auto-merge فقط با Guard و همه checks سبز و مجوز معتبر.
- هیچ Router، billing، paid fallback یا auto-reload. خطای quota، 402/429، credential یا billing یعنی توقف امن.

## 6. معیار توقف امن
ابزار آماده/میزبانی‌شده و قابل استفاده از Android در اولویت است؛ هیچ نصب، خرید یا اتصال حساب بدون مجوز جداگانه. داده عمومی/read-only مقدم است؛ هیچ API key حساب صرافی لازم یا مجاز نیست. کمبود مدرک، هزینه نامعلوم، داده stale، quota نامعلوم یا مجوز مبهم یعنی OPEN/STOPPED، نه PASS.

## 7. وضعیت و تغییر برنامه
PR #153 با merge commit 461ed4a65af011823e95311cfda2fd26b650af6c مدل Groq را در آن زمان به groq/compound تغییر داد؛ این مدل در 2026-09-21 بازنشسته شد و اکنون با openai/gpt-oss-120b جایگزین می‌شود. گزارش مالک از Pullfrog run #67 موفقیت و کشف ناسازگاری T1 را اعلام می‌کند؛ بااین‌حال کامنت GitHub روی PR #153 به run لغوشده 52610240847 اشاره دارد، پس این دو شاهد جدا نگه داشته می‌شوند. کد validator فعلی وجود رشته T1 را می‌سنجد و docs/PLAN.md آن را دارد؛ heading مستقل ## T1 بدون log خطای دقیق لازم نیست. منشن Issue #149 قبلاً به Final gate failure در run 52359489668 رسیده و برچسب‌گذاری موفق هنوز اثبات نشده است. نسخه کامل تاریخی در docs/history محفوظ است.
