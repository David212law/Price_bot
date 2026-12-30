# دفتر اهداف و برنامه اجرایی Price_bot

> نسخه اجرایی؛ آخرین بازبینی: 2026-12-30 UTC. نسخه کامل تاریخی در docs/history محفوظ است.

## 1) مأموریت پروژه
ساخت سامانه پژوهش و PAPER قابل ممیزی برای Aster، Hyperliquid، KuCoin و Wallex؛ داده معتبر، تشخیص رژیم، کشف و اعتبارسنجی سبد چنداستراتژی و شبیه‌سازی واقع‌گرایانه هزینه/اجرا. سودآوری هدف پژوهشی است، نه تضمین.

## 2) اصول طراحی و تصمیم‌های قطعی
- ابزارهای مستقل و آماده مقدم بر کد اختصاصی؛ کدنویسی فقط برای شکاف اثبات‌شده و با مجوز.
- برای هر رژیم چند استراتژی واجد شرایط می‌توان در یک سبد کنترل‌شده داشت؛ فقط سبد رژیم جاری فعال است.
- نبود سبد واجد شرایط یعنی عدم معامله.
- PAPER ONLY؛ هیچ live trading، سفارش واقعی، برداشت، انتقال وجه یا تغییر دسترسی حساب.
- همه نتایج باید قابل بازتولید، دارای timestamp، منبع، فرض و log باشند.
- ریسک و exposure در سطح portfolio کنترل شود؛ ادعای سودآوری پایدار یا live-readiness بدون OOS و PAPER مستقل پذیرفته نیست.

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
- مالک محدوده Pullfrog را به بازبینی PR، برچسب‌گذاری Issue و اصلاح CI گسترش داده است؛ اجرا فقط با task صریح در workflow_dispatch و تأیید مالک.
- Pullfrog حق approve/merge PR، تغییر Ruleset، branch protection، secrets، permissions، billing یا account settings ندارد.
- push: restricted؛ shell: disabled؛ هیچ trigger جدیدی در این تغییر افزوده نمی‌شود.
- Provider: Groq primary → Z.ai fallback؛ Nabeghe فقط manual. بدون Router/billing/paid fallback/auto-reload.
- خطای quota، 402/429، credential یا billing یعنی توقف امن؛ سهمیه/هزینه جاری باید با شواهد سنجیده شود.

## 6. معیار توقف امن
ابزار آماده/میزبانی‌شده و قابل استفاده از Android در اولویت است؛ هیچ نصب، خرید یا اتصال حساب بدون مجوز جداگانه. داده عمومی/read-only مقدم است؛ هیچ API key حساب صرافی لازم یا مجاز نیست. کمبود مدرک، هزینه نامعلوم، داده stale، quota نامعلوم یا مجوز مبهم یعنی OPEN/STOPPED، نه PASS.

## 7. وضعیت و تغییر برنامه
PR #153 در main ادغام شده است. Workflow فعلی prompt ثابت read-only را اعمال می‌کند و prompt دستی را به provider منتقل نمی‌کند. این PR فقط همین شکاف را با حفظ گیت تأیید مالک اصلاح می‌کند؛ هرگونه auto-trigger، approval یا merge در محدوده آن نیست.
