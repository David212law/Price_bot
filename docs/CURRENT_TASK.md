# کار جاری Price_bot

## کار جاری
- عنوان: تکمیل پذیرش ضدفراموشی Bale و سپس آغاز اتصال عمومی/read-only ابزارهای بازار.
- PR #102 با عنوان «Fix Bale read-only repository writes and snapshot-complete reports» در شاخه مستقل fix/bale-readonly-snapshot-20261219 آماده بازبینی/ادغام است.
- تغییرات PR: گزارش مسیر عادی از save_report واحد استفاده می‌کند و ref/commit، پنج fingerprint، مدل و provider را ثبت می‌کند؛ snapshot قبل/بعد گزارش fail-closed کنترل می‌شود.
- تغییرات PR: Health Monitor preflight بدون نوشتن قبل از poll اجرا می‌شود؛ در درخواست صریح read-only، health-state و commit مخزن skip می‌شوند و offset/journal و reporter dedup watermark در Actions cache خارج از git حفظ می‌شوند.
- CI run 50493569158 موفق: 7 suite با 17، 45، 14، 14، 9، 3 و 21 تست؛ مجموع 123 تست PASS؛ compile کنترل‌سنتر و موتور PAPER نیز PASS.
- هیچ workflow dispatch، PAPER، سفارش واقعی، secret، credential یا اتصال venue در این اصلاحات اجرا نشده است.
- محدودیت: CI رفتار را پوشش می‌دهد؛ آزمون زنده همان Bale bot پس از ادغام و read-back main هنوز لازم است.

## موارد تکمیل‌شده
- گیت پنج‌سندی fail-closed و snapshot consistency از PR #100.
- Gateway journal، atomic state و recovery at-most-once.
- گزارش‌های عادی از helper واحد با evidence snapshot و metadata مدل/provider.
- preflight سلامت بدون نوشتن و جداسازی read-only repository writes از delivery cache.
- PR #100 در main؛ CI 116 تست/7 suite PASS.
- PR #102؛ CI 123 تست/7 suite PASS.

## موارد باز
1. بازبینی head/diff و وضعیت mergeable/checkهای PR #102؛ ادغام فقط با expected_head_sha و سپس read-back از main.
2. آزمون زنده پیام تازه در همان Bale bot برای اثبات ref/commit/fingerprints و نبود commit در حالت read-only؛ پیام قبلی دوباره اجرا نشود.
3. چند probe مستقل Z.ai/Nabeghe و fallback؛ cadence Bale/Watchdog/PAPER؛ compliance عامل‌های خارجی.
4. T1 ممیزی ابزارهای مستقل و T3 اتصال عمومی/read-only به Aster، Hyperliquid Info، KuCoin و Wallex؛ هنوز هیچ venue اتصال زنده PASS ندارد.

## اقدام بعدی
- ابتدا PR #102 را با گیت پنج‌سندی، بررسی diff/head، CI موفق و mergeability کنترل‌شده ادغام و main را دوباره بخوان.
- سپس فقط با داده عمومی و بدون credential خصوصی، T3 را به‌ترتیب Aster public market-data، Hyperliquid Info، KuCoin public market-data و Wallex public REST اجرا کن؛ timestamp، schema، freshness، gaps و cross-check را ثبت کن.
- Yahoo Finance فقط cross-check تاخیری است؛ اتصال ابزار/داده نباید به معنی اتصال حساب یا مجوز معامله تلقی شود.
- PAPER ONLY؛ هیچ سفارش واقعی، برداشت یا تغییر حساب مجاز نیست.
