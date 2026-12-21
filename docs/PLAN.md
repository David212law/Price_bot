# برنامه تفصیلی مدیریت پروژه و چرخه Price_bot

## مرجع و اولویت
در تعارض، تصمیم جدیدتر و صریح مالک در PROJECT_CONTROL.md و PROJECT_PLAN.md مقدم است. وضعیت روز را از docs/STATE.md و کار واحد جاری را از docs/CURRENT_TASK.md بخوان؛ حدس نزن.

## A — ضدفراموشی و حاکمیت
### A1. منبع حقیقت
- پنج سند مرجع از شاخه هدف خوانده شوند؛ حافظه مدل، خلاصه گفتگو و checkout قدیمی مرجع وضعیت نیستند.
- STATE خلاصه وضعیت جاری و حداکثر 50 خط؛ PLAN نقشه مراحل و معیار عبور؛ CURRENT_TASK فقط یک کار جاری، محدوده، مجوز، خروجی، مانع و اقدام بعدی.

### A2. مطالعه اجباری
- scripts/project_control.py پیش از شبکه، dispatch، تحلیل، گزارش یا نوشتن عملیاتی هر پنج سند را کامل بخواند و fail-closed اعتبار، بودجه، تعارض و کامل بودن CURRENT_TASK را بررسی کند.
- entrypointهای قابل استفاده: control_center.py (legacy)، health_monitor.py، trade_reporting_agent.py و research/automated_regime_paper.py. Bale Gateway آرشیو است؛ scripts/bale_gateway.py فقط stub غیرفعال است.
- Workflowهای Groq/Z.ai و Watchdog نیز پیش از provider/GitHub API گیت شوند.
- عامل‌های سازگار AGENTS.md/Copilot instructions را بخوانند؛ تغییرات CI-trigger داشته باشند؛ عامل خارجی تا اثبات بارگذاری پنج سند compliant نیست.
- بودجه prompt: هدف 18,000 و سقف 20,000؛ STATE/PLAN/CURRENT_TASK حداکثر 4,000/4,500/5,500 کاراکتر؛ جزئیات اسناد بزرگ با read_repo_file خوانده شود.
- سند مفقود، خالی، ناخوانا، متناقض یا خارج از بودجه → توقف اقدام متأثر و گزارش. انقضای STATE به‌تنهایی با دستور صریح مالک، فقط از مسیر بازیابی A5 قابل رفع است؛ تا پایان A5 هیچ اقدام اجرایی/provider/PAPER انجام نشود.

### A3. دفتر و بازیابی
- پیش/پس هر اقدام در action_ledger ثبت شود؛ ref/commit واقعی از git rev-parse HEAD و پنج fingerprint از همان checkout گرفته شوند؛ تغییر commit یا محتوا حین خواندن/درخواست → fail-closed.
- شکست/توقف نیز ثبت شود؛ موفقیت فقط با مدرک واقعی.
- Gateway ترتیبی: in_progress، offset پس از تعیین تکلیف، atomic state و at-most-once؛ خرابی state/اجرای نامشخص → fail-closed.
- offset/journal، ledger و reporter watermark در Actions cache خارج git persist شود؛ batch مخلوط، commit عادی را حفظ کند.
- read-only: preflight سلامت بدون نوشتن؛ health-state و repo commit skip؛ گزارش عادی از save_report با ref/commit، پنج SHA، model/provider و snapshot پیش/پس.


### A4. معیارهای پذیرش ضدفراموشی
1. سند مفقود/ناخوانا/متناقض یا مجوز نامشخص → توقف امن اقدام متأثر. انقضای STATE به‌تنهایی، با مجوز صریح مالک، فقط از مسیر بازیابی A5 قابل رفع است؛ عملیات اجرایی تا پایان بازیابی ممنوع می‌ماند.
2. هر entrypoint مستقل پیش از شبکه/تغییر، گیت پنج‌سندی را اجرا کند.
3. CURRENT_TASK خالی، placeholder یا تکراری → رد شود.
4. STATE/PLAN/CURRENT_TASK کامل در prompt باشند؛ ref/commit و پنج fingerprint از یک snapshot باشند و تغییر حین درخواست رد شود.
5. failure، timeout و interrupted در ledger/state ثبت شوند و اجرای نامشخص دوباره انجام نشود.
6. Bale agent کاملاً آرشیو و از مسیرهای اجرایی حذف باشد؛ بازگردانی آن جزو برنامه جاری نیست.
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


### A5. بازیابی کنترل‌شده اسناد منقضی با مجوز صریح مالک
1. مجوز صریح مالک برای اصلاح اسناد، مجوز محدود و مستقیم برای مسیر بازیابی است؛ تأییدهای تکراری برای مراحل داخل همان محدوده لازم نیست.
2. پیش از تغییر، رکورد pre-action در action_ledger و شاخه مستقل ثبت شود.
3. هر پنج سند از همان شاخه/snapshot خوانده شوند؛ HEAD و fingerprintها ثبت و در پایان دوباره کنترل شوند.
4. تصمیم جدید مالک در PROJECT_CONTROL مقدم است؛ تعارض‌های تاریخی باید صریحاً علامت‌گذاری و متن فعال/قدیمی تفکیک شود، نه اینکه بی‌صدا حذف شود.
5. STATE و CURRENT_TASK با تاریخ، اعتبار، مرحله، مجوز، محدودیت، مانع و اقدام بعدی به‌روزرسانی شوند؛ STATE حداکثر 50 خط.
6. پس‌بررسی ledger، read-back همه فایل‌های تغییرکرده و ثبت SHA/commit الزامی است.
7. تا پایان موفق بازیابی، فقط مستندسازی و آزمون‌های غیرعملیاتی مجازند؛ provider API، workflow اجرایی، PAPER، سفارش و معامله ممنوع.
8. اگر مالک صریحاً بازیابی را مجاز نکرده باشد، یا snapshot/fingerprint قابل‌اعتماد نباشد، فقط همان اقدام متوقف می‌شود. کارهای مستقلِ امن و مجاز می‌توانند ادامه یابند.


### E. استقرار مرحله‌ای Pullfrog
1. PR-محور، فقط Workflow دستی `workflow_dispatch` با confirmation دقیق `RUN_READ_ONLY_TEST`؛ هیچ trigger خودکار در فاز نصب.
2. پیش‌نیاز owner-only: GitHub OAuth و نصب Pullfrog GitHub App فقط روی مخزن هدف؛ تا قبل از نصب، هیچ run موفقی ادعا نشود.
3. امنیت اولیه در Console: `push=disabled`، `shell=disabled`، `auto-merge=false)، `review.approve=false)، non-collaborator mentions خاموش؛ همه automationها ابتدا خاموش.
4. مدل فقط با سهمیه رایگانِ تأییدشده یا مدل رایگان؛ BYOK، بدون Router/card/auto-reload. Model tokens جدا از پلن Pullfrog هستند؛ quota نامعلوم/تمام = توقف.
5. آزمون نخست فقط خواندن پنج سند و گزارش خلاصه؛ هیچ comment/review/label/write، shell، network خارجی یا secret access.
6. پس از اثبات read-only، PR review و issue triage فقط به‌صورت مرحله‌ای و با حداقل مجوز فعال شوند؛ auto-merge و code push خاموش بمانند.
7. workflow template و جزئیات مالک‌محور در `docs/PULLFROG_SETUP.md` ثبت شده‌اند.
