# کار جاری Price_bot

## کار جاری
- عنوان: پذیرش زنده مسیر ضدفراموشی Bale و ادامه T3 اتصال عمومی/read-only.
- PR #102 با squash merge در main ادغام شد: 7f354c8e94cf54603f88eb40c2a250bb31d8623f.
- CI نهایی PR #102: run 50493982869 success؛ 7 suite با 17، 45، 14، 14، 9، 3 و 21 تست؛ مجموع 123 تست PASS؛ compile کنترل‌سنتر و موتور PAPER PASS.
- گزارش عادی اکنون از save_report واحد استفاده می‌کند؛ ref/commit واقعی checkout، پنج fingerprint، مدل و provider در خود گزارش ثبت و snapshot پیش/پس کنترل می‌شود.
- درخواست صریح read-only: preflight سلامت بدون نوشتن قبل از poll؛ health-state و commit مخزن skip؛ offset/journal، action_ledger و reporter watermark در Actions cache خارج git persist می‌شوند.
- main پس از ادغام دوباره خوانده شد؛ STATE=2822 chars/43 lines، PLAN=4468 chars/60 lines، CURRENT_TASK=2444 chars/31 lines؛ حدود بودجه اجباری رعایت شده‌اند.
- هیچ workflow dispatch، PAPER، سفارش واقعی، secret، credential یا اتصال venue در این اصلاحات اجرا نشده است.
- محدودیت: CI سبز است اما آزمون زنده پیام تازه در همان Bale bot پس از ادغام هنوز اثبات نشده؛ CI جایگزین E2E زنده نیست.

## موارد تکمیل‌شده
- گیت پنج‌سندی fail-closed و snapshot consistency از PR #100.
- Gateway journal، atomic state و recovery at-most-once.
- گزارش‌های عادی با evidence snapshot و metadata مدل/provider.
- preflight سلامت بدون نوشتن و جداسازی read-only repository writes از delivery cache.
- cache وضعیت تحویل Bale، watermark گزارش و action_ledger خارج از git.
- PR #102 در main؛ CI 123 تست/7 suite و compile PASS.

## موارد باز
1. بررسی schedule runهای main بعد از ادغام و read-back cache/persistence؛ سپس یک E2E زنده با همان Bale bot برای اثبات گزارش snapshot و نبود commit در حالت read-only.
2. چند probe مستقل Z.ai/Nabeghe و fallback؛ cadence Bale/Watchdog/PAPER؛ compliance عامل‌های خارجی.
3. T1 ممیزی ابزارهای مستقل و T3 اتصال عمومی/read-only به Aster، Hyperliquid Info، KuCoin و Wallex؛ هنوز هیچ venue اتصال زنده PASS ندارد.

## اقدام بعدی
- آخرین اجرای schedule روی main را فقط از GitHub GET بخوان و بررسی کن که workflow و cache در وضعیت سالم باشند؛ هیچ dispatch/PAPER اجرا نکن.
- T3 را فقط با داده عمومی و بدون credential خصوصی، به‌ترتیب Aster public market-data، Hyperliquid Info، KuCoin public market-data و Wallex public REST آماده/اجرا کن؛ timestamp، schema، freshness، gaps و cross-check را ثبت کن.
- Yahoo Finance فقط cross-check تاخیری است؛ اتصال داده به معنی اتصال حساب یا مجوز معامله نیست.
- PAPER ONLY؛ هیچ سفارش واقعی، برداشت یا تغییر حساب مجاز نیست.
