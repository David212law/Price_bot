# برنامه تفصیلی مدیریت پروژه و چرخه Price_bot

## مرجع و اولویت
در تعارض، تصمیم جدیدتر و صریح مالک در PROJECT_CONTROL.md و PROJECT_PLAN.md مقدم است. وضعیت روز را از docs/STATE.md و کار واحد جاری را از docs/CURRENT_TASK.md بخوان؛ حدس نزن.

## A — ضدفراموشی و حاکمیت
### A1. منبع حقیقت
- پنج سند مرجع از شاخه هدف خوانده شوند؛ حافظه مدل، خلاصه گفتگو و checkout قدیمی مرجع وضعیت نیستند.
- STATE خلاصه وضعیت جاری و حداکثر 50 خط؛ PLAN نقشه مراحل و معیار عبور؛ CURRENT_TASK فقط یک کار جاری، محدوده، مجوز، خروجی، مانع و اقدام بعدی.
- تاریخچه طولانی در PROJECT_CONTROL.md و action_ledger.md بماند، نه در prompt روزمره.

### A2. مطالعه اجباری
- scripts/project_control.py پیش از شبکه، dispatch، تحلیل، گزارش یا نوشتن عملیاتی هر پنج سند را کامل بخواند و fail-closed اعتبار، بودجه، تعارض و کامل بودن CURRENT_TASK را بررسی کند.
- entrypointها: control_center.py، health_monitor.py، trade_reporting_agent.py، research/automated_regime_paper.py و bale_gateway.py؛ Gateway پیش از credential و getUpdates گیت را اجرا کند.
- Workflow تشخیصی Groq/Z.ai و Watchdog Bale پیش از provider/GitHub API گیت را اجرا کنند؛ Watchdog فقط با schedule، اجرای دستی یا push فایل خودش فعال شود.
- عامل‌های سازگار AGENTS.md و Copilot instructions را بخوانند؛ تغییر هر سند مرجع/عامل باید CI را trigger کند؛ برای عامل خارجی بدون native support، بارگذاری واقعی پنج سند جداگانه پیکربندی و آزموده شود.
- prompt مدل هدف 18,000 و سقف سخت 20,000 کاراکتر دارد. STATE، PLAN و CURRENT_TASK به‌ترتیب حداکثر 4,000، 4,500 و 5,500 کاراکتر باشند تا کامل وارد prompt شوند. جزئیات اسناد بزرگ با read_repo_file و محدوده دقیق خوانده شود.
- سند مفقود، خالی، ناخوانا، منقضی، متناقض یا خارج از بودجه → توقف پیش از شبکه/نوشتن.

### A3. دفتر و بازیابی
- پیش از اقدام مهم: هدف، علت، محدوده، مجوز، ریسک، fingerprint پنج سند و وضعیت قبل در action_ledger؛ پس از اقدام: نتیجه، تست، مدرک، محدودیت و اقدام بعدی.
- شکست/توقف نیز ثبت شود؛ موفقیت فقط با مدرک واقعی.
- Gateway updateها را ترتیبی پردازش کند؛ in_progress پیش از اجرا، offset پس از تعیین تکلیف، نوشتن اتمیک و بدون متن پیام/token/chat id؛ state خراب fail-closed و اجرای نامشخص هرگز خودکار تکرار نشود.
- در READ_ONLY_CONTENT ابزار/Workflow خاموش است؛ نبود log در context به معنی نبود رویداد نیست.

### A4. معیارهای پذیرش ضدفراموشی
1. سند مفقود/منقضی/متناقض یا مجوز نامشخص → توقف امن.
2. هر entrypoint مستقل پیش از شبکه/تغییر، گیت پنج‌سندی را اجرا کند.
3. CURRENT_TASK خالی، placeholder یا تکراری → رد شود.
4. STATE/PLAN/CURRENT_TASK واقعی کامل در prompt مدل باشند؛ آزمون live-repository نبود excerpt را ثابت کند.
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
3. T3: proof-of-connection عمومی/read-only برای چهار venue و cross-check داده.
4. T4: اتصال ابزارهای مستقل research/backtest/regime/validation با خروجی تکرارپذیر.
5. T5: portfolio/risk و سبد چنداستراتژی رژیم‌محور؛ correlation/exposure آزموده شود.
6. T6: PAPER و مدل کامل هزینه با fill/partial/reject/latency/funding/transition.
7. T7: چرخه یکپارچه PAPER چهار venue؛ هر venue و market type جداگانه PASS.
8. T8: OOS/holdout و پایش بلندمدت؛ شواهد مستقل و تصمیم ادامه/توقف.

## D — دروازه‌های ایمنی
- هیچ مرحله‌ای خودکار مجوز خرید، نصب، اتصال حساب، credential، تغییر کد/Workflow یا سفارش ایجاد نمی‌کند.
- ابزار orchestration تحلیل‌گر یا موتور معامله نیست؛ connector مستقیم ChatGPT از اتصال Agent/Codex، مرورگر یا خروجی دستی جدا ثبت شود.
- داده یا ابزار ناکافی → OPEN؛ داده ساختگی/فرض بدون برچسب ممنوع.

## E — ساده‌سازی کنترل‌سنتر
- هدف: جداکردن مرزهای مسئولیت بدون تغییر رفتار و بدون حذف کنترل‌های ایمنی.
- مرحله 1: استخراج pure context builder به ماژول مستقل؛ گیت پنج‌سندی همچنان در entrypoint و قبل از شبکه اجرا می‌شود.
- مرحله 2: استخراج Provider adapter با قرارداد واحد؛ رفتار fallback و تمام تست‌های monkeypatch/خطا باید حفظ شوند.
- مرحله 3: استخراج GitHub adapter و حفظ allowlist دقیق ابزارها و workflowها.
- مرحله 4: تبدیل control_center.py به هماهنگ‌کننده نازک پس از عبور مراحل قبلی.
- هر مرحله در شاخه جدا، diff کوچک، CI کامل، تست regression و مسیر بازگشت؛ merge خودکار ممنوع.
- Gateway، PAPER engine، schedule، workflow و Secrets خارج از محدوده بازطراحی فعلی هستند.
- معیار تکمیل: رفتار معادل، تمام suiteها PASS، هیچ افت در fail-closed/ledger/at-most-once، و گزارش مقایسه قبل/بعد.
