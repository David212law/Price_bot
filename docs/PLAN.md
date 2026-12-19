# برنامه تفصیلی مدیریت پروژه و چرخه Price_bot

## مرجع و اولویت
در تعارض، تصمیم جدیدتر و صریح مالک در PROJECT_CONTROL.md و PROJECT_PLAN.md مقدم است. وضعیت روز را از docs/STATE.md و کار واحد جاری را از docs/CURRENT_TASK.md بخوان؛ حدس نزن.

## A — ضدفراموشی و حاکمیت
### A1. منبع حقیقت
- پنج سند مرجع از شاخه هدف خوانده شوند؛ حافظه مدل، خلاصه گفتگو و checkout قدیمی مرجع وضعیت نیستند.
- STATE خلاصه وضعیت جاری و حداکثر 50 خط؛ PLAN نقشه مراحل و معیار عبور؛ CURRENT_TASK فقط یک کار جاری، محدوده، مجوز، خروجی، مانع و اقدام بعدی.

### A2. مطالعه اجباری
- scripts/project_control.py پیش از شبکه، dispatch، تحلیل، گزارش یا نوشتن عملیاتی هر پنج سند را کامل بخواند و fail-closed اعتبار، بودجه، تعارض و کامل بودن CURRENT_TASK را بررسی کند.
- entrypointها: control_center.py، health_monitor.py، trade_reporting_agent.py، research/automated_regime_paper.py و bale_gateway.py؛ Gateway پیش از credential و getUpdates گیت را اجرا کند.
- Workflowهای Groq/Z.ai و Watchdog نیز پیش از provider/GitHub API گیت شوند.
- عامل‌های سازگار AGENTS.md/Copilot instructions را بخوانند؛ تغییرات CI-trigger داشته باشند؛ عامل خارجی تا اثبات بارگذاری پنج سند compliant نیست.
- بودجه prompt: هدف 18,000 و سقف 20,000؛ STATE/PLAN/CURRENT_TASK حداکثر 4,000/4,500/5,500 کاراکتر؛ جزئیات اسناد بزرگ با read_repo_file خوانده شود.
- سند مفقود، خالی، ناخوانا، منقضی، متناقض یا خارج از بودجه → توقف پیش از شبکه/نوشتن.

### A3. دفتر و بازیابی
- پیش/پس هر اقدام در action_ledger ثبت شود؛ ref/commit واقعی از git rev-parse HEAD و پنج fingerprint از همان checkout گرفته شوند؛ تغییر commit یا محتوا حین خواندن/درخواست → fail-closed.
- شکست/توقف نیز ثبت شود؛ موفقیت فقط با مدرک واقعی.
- Gateway ترتیبی: in_progress، offset پس از تعیین تکلیف، atomic state و at-most-once؛ خرابی state/اجرای نامشخص → fail-closed.
- offset/journal، ledger و reporter watermark در Actions cache خارج git persist شود؛ batch مخلوط، commit عادی را حفظ کند.
- read-only: preflight سلامت بدون نوشتن؛ health-state و repo commit skip؛ گزارش عادی از save_report با ref/commit، پنج SHA، model/provider و snapshot پیش/پس.


### A4. معیارهای پذیرش ضدفراموشی
1. سند مفقود/منقضی/متناقض یا مجوز نامشخص → توقف امن.
2. هر entrypoint مستقل پیش از شبکه/تغییر، گیت پنج‌سندی را اجرا کند.
3. CURRENT_TASK خالی، placeholder یا تکراری → رد شود.
4. STATE/PLAN/CURRENT_TASK کامل در prompt باشند؛ ref/commit و پنج fingerprint از یک snapshot باشند و تغییر حین درخواست رد شود.
5. failure، timeout و interrupted در ledger/state ثبت شوند و اجرای نامشخص دوباره انجام نشود.
6. Bale schedule و Watchdog با run/job/log واقعی پایش شوند؛ CI ایستا کافی نیست.
7. Z.ai چند اجرای مستقل موفق داشته باشد؛ یک probe کافی نیست.
8. جلسه جدید با اسناد فاز، کار جاری، اقدام بعدی و قواعد را درست بازیابی کند.
9. عامل خارجی فقط پس از اثبات بارگذاری پنج سند compliant محسوب شود.

## B — اهداف چرخه PAPER ONLY
- داده معتبر و cross-check برای Aster، Hyperliquid، KuCoin و Wallex؛ spot/perpetual جدا.
- تشخیص bullish/bearish/ranging با hysteresis و کنترل انتقال رژیم.
- کشف چند استراتژی و انتخاب سبد متنوع واجد شرایط برای هر رژیم.
- اعتبارسنجی train/validation/test، walk-forward، untouched holdout و کنترل leakage/data snooping.
- شبیه‌سازی PAPER رویدادمحور و هزینه کامل fee/spread/slippage/impact/funding/liquidity و انتقال رژیم.
- فقط سبد رژیم جاری فعال باشد؛ بدون نامزد واجد شرایط، عدم معامله. سودآوری یا آمادگی live بدون OOS و PAPER بلندمدت ادعا نشود.

## C — مراحل T1 تا T8
1. T1: ممیزی ابزارهای مستقل برای data/research/regime/validation/portfolio/execution/monitoring؛ ابزار مرجع یا OPEN مستند.
2. T2: تصویب جداگانه مالک برای سرویس، حساب، پلن، میزبان و سطح دسترسی؛ خرید پیش‌فرض ممنوع.
3. T3: اتصال عمومی/read-only به‌ترتیب Aster، Hyperliquid Info، KuCoin و Wallex؛ timestamp/schema/freshness/gaps ثبت و با Yahoo Finance تاخیری cross-check شود؛ بدون credential خصوصی.
4. T4: اتصال ابزارهای مستقل research/backtest/regime/validation با خروجی تکرارپذیر.
5. T5: portfolio/risk و سبد چنداستراتژی رژیم‌محور؛ correlation/exposure آزموده شود.
6. T6: PAPER و مدل کامل هزینه با fill/partial/reject/latency/funding/transition.
7. T7: چرخه یکپارچه PAPER چهار venue؛ هر venue و market type جداگانه PASS.
8. T8: OOS/holdout و پایش بلندمدت؛ شواهد مستقل و تصمیم ادامه/توقف.

## D — دروازه‌های ایمنی
- هیچ مرحله‌ای خودکار مجوز خرید، نصب، اتصال حساب، credential، تغییر کد/Workflow یا سفارش ایجاد نمی‌کند.
- ابزار orchestration تحلیل‌گر یا موتور معامله نیست؛ connector مستقیم ChatGPT از اتصال Agent/Codex، مرورگر یا خروجی دستی جدا ثبت شود.
- داده یا ابزار ناکافی → OPEN؛ داده ساختگی/فرض بدون برچسب ممنوع.


## E — مدیر خودکار چندایجنتی رایگان
- M0: ثبت برنامه در docs/FREE_MULTI_AGENT_MANAGEMENT_PLAN.md و حفظ قواعد پنج‌سندی/action ledger.
- M1: ممیزی read-only Gemini CLI API-key free tier، Qwen Code با provider رایگان مستقل/مدل محلی و Copilot Free؛ Qwen OAuth رایگان متوقف شده؛ تأیید رسمی پلن/سهمیه، نیاز به کارت یا کلید، اجرای headless، امنیت و مجوز.
- M2: آزمون ایزوله بدون secrets، حساب صرافی، PAPER یا Workflow عملیاتی؛ برنامه‌نویس PR بسازد و بازبین مستقل آن را بررسی کند.
- M3: چند اجرای تکراری برای سنجش سهمیه، نرخ خطا، 429 و پایداری؛ اتمام سهمیه یا هر هزینه احتمالی → توقف امن.
- M4: اتصال به Price_bot فقط پس از اثبات M1-M3 و مجوز جداگانه برای secrets/permissions/Workflow؛ ابتدا read-only و سپس PR.
- M5: بهره‌برداری با GitHub Actions و اتوماسیون روزانه موجود؛ بدون ساخت اتوماسیون تکراری.
- معیار عبور: بدون پرداخت، بدون کارت/تعهد مالی، دو عامل مستقل، گیت پنج‌سندی و ledger، PR/CI، توقف امن و PAPER ONLY.
- وضعیت: M0 در حال ثبت؛ M1-M5 باز. نامزدهای Qwen Code و Gemini CLI هنوز تأیید عملیاتی نیستند.
