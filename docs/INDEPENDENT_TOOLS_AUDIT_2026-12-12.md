# ممیزی ابزارهای مستقل بیرون از ریپو — 2026-12-12

## 1. هدف و محدوده
این گزارش در پاسخ به درخواست مالک تهیه شده است: انتخاب سرویس‌ها/ابزارهای مستقل و حرفه‌ای که بیرون از GitHub اجرا شوند، ترجیحاً رایگان یا کم‌هزینه باشند و با API/Webhook/MCP به چرخه Price_bot متصل شوند. GitHub فقط مرکز کنترل، دفتر، مستندات، نسخه‌بندی و شواهد می‌ماند.

این گزارش یک ممیزی عمومی و مستنداتی است؛ هیچ حسابی ساخته/متصل، ابزار نصب، اشتراک خریداری، API key دریافت یا سفارش ارسال نشده است. پوشش صرافی‌ها فقط وقتی «تأییدشده» تلقی می‌شود که مستند رسمی آن را نشان دهد.

## 2. نتیجه کلیدی
در بررسی منابع رسمی، یک SaaS رایگان و آماده پیدا نشد که کل چرخه موردنیاز ما را یکجا انجام دهد: داده چهار venue (Aster، Hyperliquid، KuCoin، Wallex)، تشخیص رژیم، کشف/انتخاب سبد چنداستراتژی، اعتبارسنجی OOS ضد-leakage، اجرای PAPER با fill/partial fill/latency، مدل کامل هزینه و انتقال رژیم، و گزارش Bale.

بنابراین انتخاب منطقی، معماری کوچک چندابزاری است؛ نه مهاجرت کامل به یک پلتفرم معاملاتی واحد. سرویس‌های پیشنهادی در این مرحله فقط برای نقش‌های محدود و قابل اثبات انتخاب می‌شوند. موتور/کد فعلی تا benchmark و مجوز جداگانه، نه حذف می‌شود و نه به‌عنوان صحیح و کامل تأیید می‌شود.

## 3. ابزارهای منتخب اولیه

### A1 — Activepieces Cloud: هماهنگ‌سازی و اتصال ابزارها
- دسته: A — سرویس مستقل میزبانی‌شده؛ پلن رایگان ابری دارد.
- قیمت/محدودیت اعلام‌شده: Free $0، ماهانه 1,000 credits، جریان‌های نامحدود، تا 5 کاربر، API و MCP؛ Webhook و HTTP piece در دسترس‌اند. سهمیه 1,000 credit برای اجرای پرتکرار یا پردازش سنگین کافی فرض نمی‌شود.
- نقش پیشنهادی: orchestration سبک؛ دریافت webhook از ابزارهای بیرونی، زمان‌بندی/ترتیب مراحل، انتقال نتیجه و ارسال گزارش به مسیرهای مجاز. محاسبات سنگین بک‌تست/داده نباید داخل آن اجرا شود.
- اتصال: API، Webhook و MCP مستند شده‌اند. صفحه رسمی می‌گوید pieces می‌توانند از طریق MCP در اختیار AI clientها قرار گیرند؛ اتصال مستقیم به همین نشست ChatGPT یا دسترسی حساب ما هنوز اثبات نشده و نباید ادعا شود.
- پوشش venue: اتصال عمومی مستقیم آماده برای Aster/Hyperliquid/KuCoin/Wallex در این ممیزی اثبات نشد؛ برای هر venue باید endpoint عمومی رسمی از طریق HTTP/Webhook و بدون کلید خصوصی برای داده عمومی آزموده شود.
- PAPER: موتور معاملاتی یا شبیه‌ساز نیست؛ صرفاً هماهنگ‌کننده است.
- تصمیم: **انتخاب اولیه برای orchestration**، مشروط به آزمون سهمیه/اتصال و مجوز مالک برای ساخت flow. لینک: https://www.activepieces.com/pricing/ و https://www.activepieces.com/pieces/webhook

### A2 — CoinGecko API Demo: داده مرجع مستقل بازار و cross-check
- دسته: A — API میزبانی‌شده.
- قیمت/محدودیت: Demo رایگان؛ 100 درخواست در دقیقه و 10,000 درخواست ماهانه. داده تاریخی روزانه/ساعتی و پوشش وسیع بازار/دارایی ذکر شده؛ محدودیت دسترسی و عمق تاریخچه تابع پلن/endpoint است.
- نقش پیشنهادی: مرجع ثانویه برای sanity check قیمت/حجم تجمیعی، metadata و مقایسه کلی بازار؛ نه منبع اصلی قیمت اجرا، order book، funding یا کارمزد venue.
- پوشش venue: داده تجمیعی چندبازاری است؛ پوشش اختصاصی و کامل همه چهار venue و همه جفت‌های موردنظر اثبات نشده است.
- PAPER: ندارد؛ ابزار داده است.
- تصمیم: **انتخاب اولیه برای cross-check کم‌هزینه**؛ هر داده‌ای که باید با قیمت قابل معامله venue برابر باشد، همچنان از API عمومی خود venue می‌آید. لینک: https://www.coingecko.com/en/api/pricing

### A3 — APIهای عمومی رسمی هر venue: مرجع اصلی داده و مشخصات اجرا
- دسته: A — سرویس‌های میزبانی‌شده توسط خود صرافی‌ها؛ رایگان برای endpointهای عمومی طبق سیاست هر venue.
- نقش پیشنهادی: OHLCV، ticker، market metadata، precision/limits، order book و در صورت انتشار عمومی funding/fee؛ داده باید با timestamp، نماد و نوع بازار دقیق ثبت شود.
- پوشش: مستند رسمی Aster V3 و testnet/public market data موجود است؛ برای Hyperliquid، KuCoin و Wallex نیز مستندات رسمی هرکدام باید endpoint به endpoint بررسی شود. این گزارش ادعای یکپارچگی کامل را نمی‌کند.
- PAPER: فقط وقتی testnet یا paper endpoint رسمی همان venue موجود و برای نوع بازار مربوطه تأیید شود؛ در غیر این صورت PAPER داخلی/شبیه‌سازی‌شده، نه سفارش واقعی.
- تصمیم: **مرجع اصلی حقیقت هر venue**؛ نه یک تجمیع‌کننده ثالث. هر نرخ fee یا حجم نامطمئن باید UNVERIFIED باقی بماند. لینک نمونه Aster: https://github.com/asterdex/api-docs

## 4. ابزارهای بررسی‌شده ولی انتخاب‌نشده برای مسیر اصلی

| ابزار | نوع و هزینه مشاهده‌شده | قابلیت مرتبط | دلیل عدم انتخاب فعلی |
|---|---|---|---|
| TradingView | SaaS؛ پلن رایگان/پلن‌های پولی | نمودار، Pine Strategy Tester، alert و Paper Trading | برای تحلیل/نمایش مفید است اما اجرای سبد چنداستراتژی و PAPER یکپارچه روی چهار venue را اثبات نمی‌کند؛ محدودیت‌های alert/webhook و پلن باید پیش از استفاده دقیق بررسی شود. |
| QuantConnect | پلتفرم ابری؛ پلن Free دارد | پژوهش، backtest و Paper Brokerage | الگوریتم سفارشی می‌خواهد؛ داده/اتصال کریپتوی مستند آن شامل Binance، Bitfinex، Bybit، Coinbase و Kraken است، نه چهار venue هدف. Paper Brokerage عمومی است، اما معادل اجرای دقیق روی Aster/Hyperliquid/KuCoin/Wallex نیست. |
| Cryptohopper | SaaS؛ ارزان‌ترین پلن مشاهده‌شده $29/mo ماهانه یا $24.16/mo سالانه؛ فقط trial سه‌روزه | Strategy Designer، Paper Trading و backtesting در پلن‌های پرداختی | رایگان دائمی نیست؛ پشتیبانی معاملاتی اعلام‌شده spot است و Futures/Margin/Options پشتیبانی نمی‌شود؛ KuCoin دارد ولی Aster، Hyperliquid و Wallex در فهرست رسمی دیده نشدند. برای هدف ما مناسب نیست. |
| CoinGlass API | SaaS داده مشتقات؛ از $35/mo ماهانه یا معادل $29/mo در پرداخت سالانه | funding، open interest، long/short، liquidation و داده مشتقات | برای داده مشتقات مفید، اما پلن رایگان API مشاهده نشد؛ پلن Hobbyist/Startup استفاده شخصی است و استفاده تجاری به Standard نیاز دارد. فعلاً به‌دلیل هزینه انتخاب نمی‌شود. |
| CoinAPI | SaaS داده بازار؛ بدون free plan دائمی، $25 اعتبار آغازین با ثبت‌نام و روش پرداخت تأییدشده | داده تاریخی/بلادرنگ، REST و WebSocket | برای آزمایش قابل بررسی است، اما پس از اعتبار اولیه پولی است؛ پیش از هزینه، نیاز و پوشش دقیق venueها باید اثبات شود. |
| Dune | SaaS داده on-chain؛ Free $0 عمدتاً view-only؛ API و query scheduling در پلن Analyst از $65/mo | تحلیل on-chain و dashboard | برای داده درون‌زنجیره‌ای مکمل است، نه منبع اصلی OHLCV، order book، fee یا execution؛ API رایگان کامل ندارد. |
| n8n | Cloud پولی؛ Community self-hosted رایگان | orchestration، webhook و integration | Cloud رایگان دائمی ندارد؛ Community نیازمند سرور، نصب و نگهداری است. در این مرحله Activepieces Cloud ساده‌تر و رایگان‌تر است. |

## 5. ماتریس تناسب با چهار venue

| ابزار/منبع | Aster | Hyperliquid | KuCoin | Wallex | نقش/وضعیت |
|---|---|---|---|---|---|
| Activepieces Cloud | نیازمند آزمون HTTP | نیازمند آزمون HTTP | نیازمند آزمون HTTP | نیازمند آزمون HTTP | هماهنگ‌سازی؛ نه موتور بازار |
| CoinGecko Demo | پوشش اختصاصی تأییدنشده | پوشش اختصاصی تأییدنشده | پوشش اختصاصی تأییدنشده | پوشش اختصاصی تأییدنشده | فقط cross-check تجمیعی |
| API رسمی venue | مستندات V3 موجود | مستندات رسمی باید endpoint به endpoint بررسی شود | مستندات رسمی باید endpoint به endpoint بررسی شود | مستندات رسمی باید endpoint به endpoint بررسی شود | مرجع اصلی هر venue |
| QuantConnect | در فهرست مستندشده نیست | در فهرست مستندشده نیست | در فهرست مستندشده نیست | در فهرست مستندشده نیست | رد برای مسیر اصلی |
| Cryptohopper | در فهرست نیست | در فهرست نیست | Spot پشتیبانی می‌شود | در فهرست نیست | رد؛ Futures هم پشتیبانی نمی‌شود |

«در فهرست نیست» به معنی عدم پشتیبانی در زمان ممیزی منابع رسمی است؛ این وضعیت باید پیش از هر تصمیم آینده دوباره بررسی شود.

## 6. معماری پیشنهادی منتخب
1. **داده اصلی:** API عمومی رسمی هر venue؛ هر بازار/نوع قرارداد جداگانه و با status کیفیت مستقل.
2. **اعتبارسنجی ثانویه:** CoinGecko Demo برای cross-check قیمت و metadata تجمیعی، نه برای قیمت fill یا fee.
3. **هماهنگ‌سازی:** Activepieces Cloud Free برای webhook/schedule/HTTP و انتقال وضعیت/گزارش؛ ابتدا فقط flow آزمایشی read-only.
4. **پژوهش و اجرای PAPER:** فعلاً ابزار SaaS واحدِ رایگان و سازگار با هر چهار venue تأیید نشده است. ابزارهای فعلی ریپو فقط baseline/نامزد مقایسه‌اند؛ هیچ‌کدام صرفاً به‌دلیل نصب بودن انتخاب نهایی نیستند.
5. **اعتبارسنجی مستقل:** یک منبع/موتور دوم برای داده و نتایج؛ گزارش OOS و holdout باید مستقل و دست‌نخورده بماند.
6. **کنترل و ثبت:** GitHub و دفتر پروژه؛ کنترل‌سنتر/Bale طبق مسیر موجود. Activepieces جایگزین کنترل‌سنتر یا درگاه Bale نمی‌شود.
7. **PAPER-only:** هیچ کلید دارای مجوز معامله یا برداشت در این مرحله دریافت/ذخیره/متصل نمی‌شود. اگر در آینده اتصال حساب لازم شد، فقط کلید PAPER/testnet یا مجوز read-only، با حداقل دسترسی و پس از تأیید صریح.

## 7. شکاف‌هایی که هنوز ابزار مستقل منتخب ندارند
- کشف و رتبه‌بندی استراتژی‌ها برای هر رژیم با کنترل data snooping و multiple testing.
- ساخت سبد چنداستراتژی با وزن‌دهی/تخصیص سرمایه و محدودیت exposure.
- تشخیص رژیم و transition با hysteresis/cooldown خارج از نمونه.
- شبیه‌سازی execution با order book، latency، partial fill، reject و market impact برای چهار venue.
- مدل هزینه دقیق شامل fee، spread، slippage، funding، liquidity و هزینه تغییر رژیم.
- اجرای PAPER چندvenue و گزارش یکپارچه و قابل بازتولید.

هیچ سرویس بررسی‌شده‌ای این شکاف‌ها را به‌صورت رایگان و آماده برای چهار venue هدف پوشش نمی‌دهد. تا وقتی benchmark مستقل این موضوع را روشن نکرده، وعده «جایگزینی کامل کد ریپو» یا «چرخه آماده» نادرست است.

## 8. گام بعد و معیار پذیرش
1. با مجوز جداگانه مالک، یک proof-of-connection صرفاً read-only در Activepieces برای دریافت داده عمومی از هر چهار venue بسازیم؛ هیچ credential خصوصی.
2. یک مجموعه نماد/بازه/تایم‌فریم یکسان را با API رسمی venue و CoinGecko cross-check کنیم؛ اختلاف‌ها و gaps ثبت شوند.
3. اگر این مرحله موفق بود، سرویس‌های تخصصی regime/backtest/execution را با همان داده و هزینه benchmark کنیم؛ هیچ سرویس پولی بدون تأیید بودجه انتخاب نشود.
4. فقط پس از اثبات پوشش و صحت، طرح اتصال ابزار منتخب به ریپو ارائه شود؛ هر تغییر کد/Workflow یا اتصال حساب نیازمند مجوز جداگانه است.

## 9. منابع رسمی بررسی‌شده
- Activepieces pricing: https://www.activepieces.com/pricing/
- Activepieces Webhook / MCP: https://www.activepieces.com/pieces/webhook
- CoinGecko API pricing: https://www.coingecko.com/en/api/pricing
- QuantConnect pricing: https://www.quantconnect.com/pricing/
- QuantConnect crypto data sources: https://www.quantconnect.com/docs/v2/cloud-platform/datasets/quantconnect/crypto
- QuantConnect paper trading: https://www.quantconnect.com/docs/v2/cloud-platform/live-trading/brokerages/quantconnect-paper-trading
- QuantConnect brokerages: https://www.quantconnect.com/docs/v2/cloud-platform/live-trading/brokerages
- Cryptohopper pricing: https://www.cryptohopper.com/pricing
- Cryptohopper supported exchanges: https://www.cryptohopper.com/features/exchanges
- Cryptohopper spot-only limitation: https://support.cryptohopper.com/en/articles/8991010-what-are-cryptocurrency-exchange-options-and-supported-features
- CoinGlass pricing: https://www.coinglass.com/pricing
- CoinGlass plans and permissions: https://docs.coinglass.com/reference/plans-and-permissions
- CoinAPI pricing: https://www.coinapi.io/products/market-data-api/pricing
- Dune pricing: https://dune.com/pricing
- n8n deployment choices: https://github.com/n8n-io/n8n-docs/blob/main/docs/get-started/choose-how-to-use-n8n.md
- n8n pricing: https://n8n.io/pricing/
- Aster official API docs: https://github.com/asterdex/api-docs

## 10. محدودیت و وضعیت
- قیمت‌ها و سهمیه‌ها همان اطلاعات نمایش‌داده‌شده در صفحات رسمی هنگام ممیزی 2026-12-12 هستند و ممکن است تغییر کنند.
- این گزارش انتخاب اولیه ابزارهاست، نه تأیید اتصال، امنیت حساب، پوشش کامل بازار یا دقت عملکرد.
- هیچ ابزار نصب، خرید، ثبت‌نام یا متصل نشده؛ هیچ سفارش یا اجرای PAPER انجام نشده است.
- PAPER-only پابرجاست؛ P2 همچنان PASS_WITH_WARNINGS و باز است؛ عامل Grok و workflowهای محافظت‌شده تغییر نکردند.

## 11. بازبینی تکمیلی ابزارها و اتصال‌ها — 2026-12-18

### 11.1 نتیجه جست‌وجوی Plugin Directory و اتصال‌های موجود
- جست‌وجوی Plugin Directory برای Aster DEX، Hyperliquid، KuCoin، Wallex، Gainium، Activepieces و ابزار عمومی REST/HTTP، اتصال مستقیم قابل‌استفاده در این نشست پیدا نکرد. بنابراین هیچ‌کدام را به‌عنوان Connector متصل ChatGPT معرفی نمی‌کنیم.
- Windsor.ai موجود است و connector با شناسه yahoo_finance_price و account نمایشی BTC-USD,ETH-USD در فهرست اتصال‌ها دیده شد. get_fields برای symbol/date/close/data_fetched_at موفق شد؛ یک خواندن read-only برای 2026-12-17 تعداد 2,748 ردیف برگرداند، اما پاسخ صریحاً cached بود و گفت پلن فعلی refresh درخواستی/ساعتی ندارد. این اتصال فقط cross-check تاریخی/تاخیری است؛ نه quote زنده و نه داده venue-specific.
- Activepieces همچنان فقط نامزد orchestration است. صفحه رسمی جاری Free را $0 با 1,000 credits/month، جریان‌های نامحدود و حداکثر 5 کاربر نشان می‌دهد؛ Webhook و MCP قابل استفاده‌اند، اما اتصال همین پروژه Price_bot به ChatGPT/Activepieces اثبات نشده و پروژه رسانه کاربر نباید بدون مجوز دست‌کاری شود.

### 11.2 نامزد جدید Gainium — ارزیابی و تصمیم
- مستند رسمی MCP دو مسیر را تفکیک می‌کند: read-only در https://mcp.gainium.io/read و read+write در https://mcp.gainium.io/mcp؛ اتصال read-only برای مشاهده bot/deal/screener/backtest/preset است و معامله یا جابه‌جایی وجه انجام نمی‌دهد. راهنمای عمومی می‌گوید ChatGPT را می‌توان از مسیر connector directory متصل کرد، اما جست‌وجوی Plugin Directory در نشست حاضر Gainium را برنگرداند؛ اتصال واقعی در دسترس نیست.
- صفحه قیمت رسمی Free را 250 bot credits و 0 consumable credits، single-pair bots و صرافی‌های Bybit/Bitget/KuCoin/Hyperliquid/Aster نشان می‌دهد. هر backtest server-side از طریق MCP/API مصرف‌کننده consumable credits است؛ بنابراین اجرای بک‌تست از سمت AI در پلن Free بدون اعتبار مصرفی قابل اتکا نیست، هرچند backtest مرورگری/کلاینتی ممکن است.
- Paper Trading Help Center مورخ 2026-12-02، exchangeهای paper را Binance/Bybit/KuCoin/OKX/Coinbase معرفی می‌کند و Aster را در این فهرست ندارد؛ در مقابل صفحه محصول/راهنمای Aster ادعای paper/backtest برای Aster دارد. راهنمای اتصال Aster مورخ 2026-12-16 تصریح می‌کند Aster در beta است، نیازمند wallet و deposit است و beta testers live trade می‌کنند؛ اتصال API wallet نیز اجازه place/cancel order دارد و builder fee برابر 0.07% spot و 0.045% perpetuals دارد.
- نتیجه: Gainium نامزد محدود برای بررسی بیشتر در حوزه grid/DCA/combo و paper روی KuCoin است، نه ابزار مرجع چرخه. به علت نبود Wallex، محدودیت server-side MCP در Free، نبود connector قابل‌استفاده در نشست، و ابهام/ریسک live در Aster beta، هیچ حساب، wallet، کلید یا اتصال انجام نمی‌شود. Gainium برای چرخه کامل چهار venue رد/OPEN می‌ماند.

### 11.3 Tradoor Terminal
- مخزن رسمی Tradoor Terminal، داده زنده بازار از 26 venue را تبلیغ می‌کند؛ اما قابلیت Paper Trading مستندشده فقط Binance BTC/ETH/SOL perpetual است. بنابراین داده/نمودار آن می‌تواند مکمل تحلیل دستی باشد، ولی برای PAPER چهار venue یا اتصال قابل‌ممیزی ChatGPT ابزار مرجع نیست.

### 11.4 وضعیت اتصال واقعی APIهای venue
- Aster Futures V3 و Spot V3، Hyperliquid Info POST، KuCoin public market data و Wallex public REST/WebSocket در مستندات رسمی بررسی شدند؛ KuCoin در 2026-11-02 دسترسی عمومی orderbook را اعلام کرده است.
- تلاش بازکردن مستقیم Aster/Wallex از ابزار وب موفق نشد؛ پاسخ KuCoin در ابزار وب داده قدیمی/cached بود. ابزارهای متصل فعلی HTTP دلخواه GET/POST در اختیار این نشست نمی‌گذارند؛ Hyperliquid نیز POST JSON می‌خواهد. بنابراین هیچ venue در این بازبینی CONNECTED/PASS زنده نیست.
- وضعیت T1: ادامه‌دار؛ Activepieces فقط orchestration، API رسمی venueها منبع داده، Yahoo Finance فقط cross-check تاخیری. ابزار مرجع مستقل برای strategy discovery، regime, statistical validation, portfolio/risk و execution simulation کامل هنوز انتخاب نشده است. T3 همچنان OPEN.

### منابع رسمی تکمیلی
- Aster V3 General Info: https://asterdex.github.io/aster-api-website/spot-v3/general-info/
- Aster public market-data skill reference: https://github.com/asterdex/aster-skills-hub/blob/main/skills/aster-api-market-data-v3/SKILL.md
- Hyperliquid Info endpoint: https://hyperliquid.gitbook.io/Hyperliquid-docs/for-developers/api/info-endpoint
- KuCoin Klines: https://www.kucoin.com/docs-new/rest/spot-trading/market-data/get-klines
- KuCoin public orderbook announcement: https://www.kucoin.com/announcement/ph-announcement-on-get-orderbook-api-adjustments
- Wallex official API: https://api-docs.wallex.ir/
- Activepieces pricing: https://www.activepieces.com/pricing/
- Activepieces Webhook: https://www.activepieces.com/pieces/webhook
- Gainium pricing: https://gainium.io/pricing
- Gainium MCP: https://gainium.io/help/mcp
- Gainium paper trading: https://gainium.io/help/paper-trading-forward-testing
- Gainium Aster beta connection: https://gainium.io/help/connect-to-aster
- Tradoor Terminal: https://github.com/tradoor-terminal/tradoor
