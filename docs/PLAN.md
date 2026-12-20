# برنامه تفصیلی مدیریت پروژه و چرخه Price_bot

## مرجع و اولویت
در تعارض، تصمیم جدیدتر و صریح مالک در PROJECT_CONTROL.md و PROJECT_PLAN.md مقدم است. وضعیت روز را از docs/STATE.md و کار واحد جاری را از docs/CURRENT_TASK.md بخوان؛ حدس نزن.

## A — ضدفراموشی و حاکمیت
### A1. منبع حقیقت
- پنج سند مرجع از شاخه هدف خوانده شوند؛ حافظه مدل، خلاصه گفتگو و checkout قدیمی مرجع وضعیت نیستند.
- STATE حداکثر 50 خط؛ CURRENT_TASK فقط یک کار جاری، محدوده، مجوز، خروجی، مانع و اقدام بعدی.

### A2. مطالعه اجباری
- scripts/project_control.py پیش از شبکه، dispatch، تحلیل، گزارش یا نوشتن عملیاتی هر پنج سند را کامل بخواند و fail-closed اعتبار، بودجه، تعارض و کامل بودن CURRENT_TASK را بررسی کند.
- entrypointها: control_center.py (legacy)، health_monitor.py، trade_reporting_agent.py، research/automated_regime_paper.py و دستیار Groq. Bale Gateway آرشیو است و scripts/bale_gateway.py فقط stub غیرفعال است.
- عامل‌های سازگار AGENTS.md/Copilot instructions را بخوانند؛ عامل خارجی تا اثبات بارگذاری پنج سند compliant نیست.
- بودجه prompt: هدف 18,000 و سقف 20,000؛ STATE/PLAN/CURRENT_TASK حداکثر 4,000/4,500/5,500 کاراکتر.
- سند مفقود، خالی، ناخوانا، منقضی، متناقض یا خارج از بودجه → توقف پیش از شبکه/نوشتن.

### A3. دفتر و بازیابی
- پیش/پس هر اقدام در action_ledger ثبت شود؛ ref/commit و پنج fingerprint از یک snapshot گرفته شوند؛ تغییر نسخه حین اقدام → fail-closed.
- شکست، timeout و توقف نیز ثبت شوند؛ موفقیت فقط با مدرک واقعی.
- Gateway ترتیبی، state اتمیک و at-most-once؛ اجرای نامشخص → توقف امن.

### A4. معیارهای پذیرش ضدفراموشی
1. سند مفقود/منقضی/متناقض یا مجوز نامشخص → توقف امن.
2. هر entrypoint پیش از شبکه/تغییر، گیت پنج‌سندی را اجرا کند.
3. CURRENT_TASK خالی یا placeholder → رد شود.
4. ref/commit و fingerprintها از یک snapshot باشند.
5. شکست/timeout/interrupted در دفتر ثبت شود و اجرای نامشخص تکرار نشود.
6. Bale کاملاً آرشیو بماند.
7. عامل خارجی فقط پس از اثبات بارگذاری پنج سند compliant است.

## B — اهداف چرخه PAPER ONLY
- داده معتبر و cross-check برای Aster، Hyperliquid، KuCoin و Wallex؛ spot/perpetual جدا.
- تشخیص bullish/bearish/ranging با hysteresis و کنترل انتقال رژیم.
- کشف چند استراتژی و انتخاب سبد متنوع واجد شرایط برای هر رژیم.
- train/validation/test، walk-forward، untouched holdout و کنترل leakage/data snooping.
- شبیه‌سازی PAPER رویدادمحور با fee/spread/slippage/impact/funding/liquidity.
- فقط سبد رژیم جاری فعال؛ بدون نامزد واجد شرایط، عدم معامله. سودآوری بدون OOS و PAPER بلندمدت ادعا نشود.

## C — مراحل T1 تا T8
1. T1: ممیزی ابزارهای مستقل data/research/regime/validation/portfolio/execution/monitoring؛ ابزار مرجع یا OPEN مستند.
2. T2: تصویب مالک برای سرویس، حساب، پلن، میزبان و سطح دسترسی؛ خرید پیش‌فرض ممنوع.
3. T3: اتصال عمومی/read-only چهار venue؛ timestamp/schema/freshness/gaps و cross-check ثبت شود؛ بدون credential خصوصی.
4. T4: ابزارهای مستقل research/backtest/regime/validation با خروجی تکرارپذیر.
5. T5: portfolio/risk و سبد چنداستراتژی رژیم‌محور؛ correlation/exposure آزموده شود.
6. T6: PAPER و مدل کامل هزینه با fill/partial/reject/latency/funding/transition.
7. T7: چرخه یکپارچه PAPER چهار venue؛ هر venue و market type جداگانه PASS.
8. T8: OOS/holdout و پایش بلندمدت؛ شواهد مستقل و تصمیم ادامه/توقف.

## D — دروازه‌های ایمنی
- هیچ مرحله‌ای خودکار مجوز خرید، نصب، اتصال حساب، credential، تغییر کد/Workflow یا سفارش ایجاد نمی‌کند.
- ابزار orchestration تحلیل‌گر یا موتور معامله نیست؛ connector مستقیم ChatGPT از اتصال Agent/Codex، مرورگر یا خروجی دستی جدا ثبت شود.
- داده یا ابزار ناکافی → OPEN؛ داده ساختگی/فرض بدون برچسب ممنوع.

## E — دستیار مدیریت ریپو و ایجنت‌های کم‌کدنویسی
- Groq: PR review، Issue triage، گزارش دستی و روزانه؛ گیت پنج‌سندی پیش از provider؛ HTTP 403 با body تشخیص داده شود، نه حدس User-Agent.
- Workflow: حداقل contents:read، pull-requests:write و issues:write؛ بدون merge/autofix یا دسترسی معاملاتی.
- Pullfrog و CodeRabbit جداگانه و ابتدا review-only ارزیابی شوند؛ اتصال ثالث با اقدام مالک.
- اتمام سهمیه، billing اجباری یا عدم دسترسی = توقف امن. مدیر ChatGPT، دستیار Groq و بازبین مستقل نقش‌های جدا دارند.
