# برنامه تفصیلی مدیریت پروژه و چرخه Price_bot

## مرجع و اولویت
در تعارض، تصمیم جدیدتر مالک در PROJECT_CONTROL.md و PROJECT_PLAN.md مقدم است. وضعیت را از docs/STATE.md و کار واحد را از docs/CURRENT_TASK.md بخوان؛ حدس نزن.

## A — ضدفراموشی و حاکمیت
### A1. منبع حقیقت
- پنج سند مرجع از شاخه هدف منبع حقیقت‌اند؛ حافظه مدل، خلاصه گفتگو و checkout قدیمی مرجع وضعیت نیستند.
- STATE حداکثر 50 خط؛ PLAN نقشه مراحل؛ CURRENT_TASK فقط یک کار جاری، محدوده، مجوز، خروجی، مانع و اقدام بعدی.
- تاریخچه در PROJECT_CONTROL.md و action_ledger.md بماند، نه prompt روزمره.

### A2. مطالعه اجباری
- scripts/project_control.py پیش از شبکه، dispatch، تحلیل، گزارش یا نوشتن، هر پنج سند را کامل بخواند و اعتبار، بودجه، انقضا، تعارض و CURRENT_TASK را fail-closed بررسی کند.
- entrypointها: control_center.py، health_monitor.py، trade_reporting_agent.py، automated_regime_paper.py و bale_gateway.py؛ Gateway پیش از credential/network گیت شود.
- Workflow تشخیصی Provider و Watchdog نیز پیش از provider/GitHub API گیت شوند؛ عامل‌های سازگار AGENTS.md و Copilot instructions را بخوانند. تبعیت عامل خارجی فقط با آزمون مستقل اثبات می‌شود.
- prompt هدف 18,000 و سقف سخت 20,000 کاراکتر؛ STATE/PLAN/CURRENT_TASK به‌ترتیب حداکثر 4,000/4,500/5,500 کاراکتر. جزئیات غایب با read_repo_file و محدوده دقیق خوانده شود.
- سند مفقود، خالی، ناخوانا، منقضی، متناقض یا خارج بودجه → توقف پیش از شبکه/نوشتن.

### A3. دفتر و بازیابی
- پیش از اقدام مهم: هدف، علت، محدوده، مجوز، ریسک، fingerprint پنج سند و وضعیت قبل در action_ledger؛ پس از اقدام نتیجه، تست، مدرک، محدودیت و اقدام بعدی.
- شکست/توقف نیز ثبت شود؛ موفقیت فقط با مدرک واقعی.
- Gateway: پردازش ترتیبی، in_progress پیش از اجرا، offset پس از تعیین تکلیف، atomic state؛ state خراب fail-closed و اجرای نامشخص هرگز replay نشود.
- READ_ONLY_CONTENT ابزار/Workflow را خاموش می‌کند؛ نبود log در context به معنی نبود رویداد نیست.

### A4. معیارهای پذیرش
1. سند/مجوز نامعتبر یا نامشخص → توقف امن.
2. همه entrypointها پیش از شبکه/تغییر گیت پنج‌سندی را اجرا کنند.
3. CURRENT_TASK خالی/placeholder/تکراری رد شود.
4. context واقعی و کامل در prompt با آزمون live-repository اثبات شود.
5. failure/timeout/interrupted ثبت شود و replay خودکار نشود.
6. schedule، Provider و compliance عامل خارجی با شواهد مستقل آزموده شوند؛ CI ایستا کافی نیست.

## B — چرخه PAPER ONLY
- داده معتبر برای Aster، Hyperliquid، KuCoin و Wallex؛ spot/perpetual جدا.
- تشخیص bullish/bearish/ranging با hysteresis و کنترل انتقال رژیم.
- کشف چند استراتژی و سبد متنوع؛ فقط سبد رژیم جاری فعال و در نبود نامزد واجد شرایط عدم معامله.
- train/validation/test، walk-forward، holdout دست‌نخورده و کنترل leakage/data snooping.
- شبیه‌سازی PAPER و هزینه کامل fee/spread/slippage/impact/funding/liquidity و انتقال رژیم.
- بدون OOS و PAPER بلندمدت، سودآوری یا آمادگی live ادعا نشود.

## C — مراحل T1 تا T8
1. T1 ممیزی ابزارهای data/research/regime/validation/portfolio/execution/monitoring.
2. T2 تصویب جداگانه سرویس، حساب، پلن، میزبان و سطح دسترسی؛ خرید پیش‌فرض ممنوع.
3. T3 اتصال عمومی/read-only و cross-check چهار venue.
4. T4 ابزارهای research/backtest/regime/validation با خروجی تکرارپذیر.
5. T5 سبد چنداستراتژی و portfolio/risk؛ آزمون correlation/exposure.
6. T6 PAPER و مدل کامل هزینه/fill/latency/transition.
7. T7 چرخه PAPER چهار venue؛ PASS مستقل برای هر venue و market type.
8. T8 OOS/holdout و پایش بلندمدت با شواهد مستقل.

## D — دروازه‌های ایمنی
- هیچ مرحله‌ای خودکار مجوز خرید، نصب، اتصال حساب، credential، تغییر کد/Workflow یا سفارش ایجاد نمی‌کند.
- ابزار orchestration تحلیل‌گر یا موتور معامله نیست؛ اتصال Agent/Codex از اتصال مستقیم ChatGPT جدا ثبت شود.
- داده یا ابزار ناکافی → OPEN؛ داده ساختگی/فرض بدون برچسب ممنوع.

## E — ساده‌سازی کنترل‌سنتر
- هدف: جداسازی مسئولیت‌ها بدون تغییر رفتار یا حذف ایمنی.
- 1: استخراج pure context builder؛ گیت پنج‌سندی در entrypoint باقی بماند.
- 2: Provider adapter واحد؛ fallback و تست‌های monkeypatch/خطا حفظ شوند.
- 3: GitHub adapter جدا؛ allowlist ابزارها/workflowها بدون گسترش.
- 4: تبدیل control_center.py به هماهنگ‌کننده نازک پس از عبور مراحل قبل.
- هر مرحله شاخه جدا، diff کوچک، CI کامل، regression و مسیر بازگشت؛ merge خودکار ممنوع.
- Gateway، PAPER engine، schedule، workflow و Secrets خارج از محدوده‌اند.
- معیار تکمیل: رفتار معادل، تمام suiteها PASS و عدم افت در fail-closed/ledger/at-most-once.
