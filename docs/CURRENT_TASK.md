# کار جاری Price_bot

## کار جاری
- عنوان: تکمیل proof-of-connection عمومی/read-only و پذیرش زنده ضدفراموشی Bale.
- PR #102 در main ادغام شد: 7f354c8e94cf54603f88eb40c2a250bb31d8623f؛ CI run 50493982869 با 123 تست/7 suite و compile PASS.
- ضدفراموشی: گزارش عادی دارای ref/commit، پنج fingerprint، مدل/provider و کنترل snapshot است؛ read-only preflight بدون نوشتن، skip کردن repo commit و cache بیرون git برای offset، action_ledger و reporter watermark پیاده شده است.
- اتصال عمومی داده چهار venue در pipeline موجود مشاهده شد: run 50447741320 موفق؛ Aster/Hyperliquid/KuCoin با CCXT و Wallex با REST، 4h candles دریافت کردند.
- P2 branch work/p2-data-integrity-2026-12-11، head ba1c5fe2369bb4fce3d3927323962f9f45beb3bb؛ CI run 48865483217 موفق: 6 بازار، 0 data failure، 2 fee تأییدنشده Wallex، 2 history trim و 2 unresolved gap recovery؛ وضعیت PASS_WITH_WARNINGS، شاخه ادغام نشده و محدودیت‌هایش پابرجاست.
- این اتصال، GitHub Actions runtime است؛ اتصال مستقیم venue به ChatGPT plugin/API در این نشست وجود ندارد.
- T3 کامل هنوز OPEN است: cross-check مستقل، freshness/gap runtime و feeهای Wallex باید شواهد بگیرند. آزمون زنده Bale/cache پس از ادغام نیز هنوز ثبت نشده است.
- هیچ workflow dispatch، PAPER جدید، سفارش واقعی، secret، credential یا اتصال حساب در این بررسی اجرا نشده است.

## موارد تکمیل‌شده
- گیت پنج‌سندی fail-closed، snapshot consistency و report evidence.
- PR #102 در main؛ CI 123 تست/7 suite PASS.
- public market data read در pipeline برای هر چهار venue؛ P2 quality branch PASS_WITH_WARNINGS با 6 بازار.
- Gateway journal، atomic state و recovery at-most-once؛ read-only cache برای offset، ledger و reporter watermark.

## موارد باز
1. آزمون زنده همان Bale bot پس از ادغام برای اثبات read-only بدون repo commit و حفظ cache.
2. تکمیل T3: timestamp/schema/freshness/gap/rate-limit و cross-check مستقل؛ حل fee/history warningهای Wallex بدون حدس.
3. اتصال Yahoo Finance cross-check از طریق Windsor.ai فقط پس از تکمیل اتصال مالک؛ T1/T4 ابزارهای مستقل research/regime/validation/portfolio همچنان باز.

## اقدام بعدی
- فقط GET از GitHub برای بررسی آخرین schedule runهای main؛ بدون dispatch/PAPER.
- T3 را با داده عمومی موجود و artifactهای runهای موفق تکمیل کن؛ هر هشدار یا نبود مدرک OPEN بماند، داده ساختگی/fee proxy به PASS تبدیل نشود.
- هیچ credential خصوصی، مجوز معامله، سفارش واقعی یا برداشت مجاز نیست؛ PAPER ONLY.
