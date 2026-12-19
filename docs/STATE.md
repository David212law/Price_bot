# وضعیت جاری پروژه Price_bot

> آخرین به‌روزرسانی: 2026-12-19 (UTC)
> اعتبار: تا 2026-12-21؛ پس از آن پنج سند مرجع دوباره خوانده و این خلاصه بازبینی شود.
> مرجع نهایی: PROJECT_CONTROL.md و PROJECT_PLAN.md؛ این فایل جایگزین اسناد اصلی نیست.

## مأموریت
پژوهش و PAPER قابل ممیزی، ابزارمحور و کم‌کد برای Aster، Hyperliquid، KuCoin و Wallex؛ معامله واقعی، برداشت و تغییر مجوز حساب ممنوع است.

## ضدفراموشی — وضعیت و شواهد
- گیت مشترک project_control.py هر پنج سند را کامل می‌خواند و در ورودی‌های عملیاتی fail-closed اعتبار، بودجه، انقضا، تعارض و کامل بودن CURRENT_TASK را بررسی می‌کند.
- snapshot واقعی از git rev-parse HEAD و پنج fingerprint قبل/بعد درخواست کنترل می‌شود؛ تغییر نسخه یا محتوا باعث توقف می‌شود.
- Gateway journal، in_progress، offset پس از تعیین تکلیف، نوشتن اتمیک و recovery at-most-once دارد؛ آزمون‌های fault/recovery در CI پوشش داده شده‌اند.
- PR #100 در main ادغام شد؛ CI run 50485444572، 116 تست/7 suite و compile کنترل‌سنتر/PAPER موفق بود.
- PR #102 با squash merge در main: 7f354c8e94cf54603f88eb40c2a250bb31d8623f؛ مسیر عادی گزارش از save_report واحد، ref/commit، پنج SHA-256 و مدل/provider استفاده می‌کند و snapshot پیش/پس کنترل می‌شود.
- PR #102 همچنین preflight سلامت بدون نوشتن را قبل از Gateway اجرا می‌کند؛ برای درخواست صریح فقط‌خواندنی، health-state و commit مخزن skip می‌شوند و offset/journal، action_ledger و watermark گزارش در GitHub Actions cache خارج از git نگهداری می‌شوند.
- CI نهایی PR #102: run 50493569158، هفت suite با 17، 45، 14، 14، 9، 3 و 21 تست؛ مجموع 123 تست PASS؛ compile کنترل‌سنتر و PAPER PASS.
- داده عمومی چهار venue در run 50447741320 دریافت شد. P2 run 48865483217: Aster/Hyperliquid/KuCoin spot+futures چهار بازار 1500 bar، بدون gap؛ Wallex دو بازار فقط 481 bar، یک gap تاریخی 8h و 1019 bar trim؛ fee/volume unit تأییدنشده. PASS_WITH_WARNINGS؛ شاخه P2 ادغام نشده.
- Yahoo Finance BTC-USD/ETH-USD از Windsor.ai متصل است؛ pull read-only برابر 1660 ردیف، 829 close معتبر برای هر نماد، data_fetched_at=2026-12-19T13:48:06Z و cache_age خالی. Timestamp هر bar در خروجی نیست، پس cross-check دقیق هنوز OPEN است.
- main run 50447741320 برای Wallex آخرین candle را 05:00Z در run 05:16Z و fee proxy=0.0006 ثبت کرده؛ bar ممکن است ناقص/ناهم‌تراز باشد. تا ادغام/اثبات adapter P2، Wallex برای PASS پذیرفته نیست.
- این شواهد runtime/CI هستند؛ پذیرش زنده مسیر پیام Bale و cache پس از ادغام هنوز انجام نشده است.
- تفویض مالک در 2026-12-19: ایجنت نگهداری برای اصلاحات محدود ضدفراموشی/نظارت/سلامت/Gateway می‌تواند شاخه بسازد، تست کند و PR خودش را فقط پس از عبور کامل از بند 11 PROJECT_CONTROL ادغام کند.
- تفویض شامل trading/PAPER logic، strategy، venue، secrets، permissions، حساب، هزینه یا PR دیگران نیست؛ هر گیت نامعلوم/ناموفق → توقف امن.
- عدم فراموشی مطلق یا تبعیت تمام عامل‌های خارجی تضمین‌شدنی نیست؛ فقط مسیرهای آزموده‌شده compliant محسوب می‌شوند.

## موارد باز
- برنامه مدیر چندایجنتی رایگان در docs/FREE_MULTI_AGENT_MANAGEMENT_PLAN.md ثبت شده؛ Qwen OAuth رایگان متوقف شده؛ Gemini CLI API-key free tier نامزد مشروط است؛ ارزیابی read-only و آزمون ایزوله پیش از هر اتصال لازم است.
1. پس از ادغام PR #102، یک پیام تازه به همان Bale bot برای تأیید زنده گزارش snapshot و عدم commit در حالت read-only؛ اجرای پیام تکراری ممنوع.
2. چند اجرای مستقل Z.ai/Nabeghe و fallback؛ یک probe کافی نیست.
3. cadence مستقل Bale، Watchdog و PAPER با run/job/log واقعی هنوز اثبات کامل نشده است.
4. compliance عامل‌های خارجی با receipt/hash/version باز است.
5. T1 ممیزی ابزارهای مستقل و T3 اتصال عمومی چهار venue هنوز شواهد زنده PASS ندارند.

## قواعد حیاتی
- هیچ معامله واقعی مجاز نیست؛ فقط سبد رژیم جاری فعال باشد.
- PAPER ONLY؛ هیچ سفارش واقعی، برداشت، انتقال وجه یا تغییر حساب مجاز نیست.
- Secret/credential خوانده یا چاپ نشود.
- پنج سند شاخه هدف پیش از هر اقدام خوانده شوند؛ اقدام مهم پیش/پس در action_ledger ثبت شود.
- CI، فعال بودن Workflow یا dispatch پذیرفته‌شده به‌تنهایی اثبات اجرای موفق نیست.
- حافظه مکالمه و خلاصه مدل مرجع وضعیت نیستند؛ هر جلسه با اسناد شاخه هدف آغاز شود.
- اتصال ابزارها فقط عمومی/read-only و بدون credential خصوصی آغاز شود.

## فایل‌های اجباری برای مطالعه
1. PROJECT_CONTROL.md
2. PROJECT_PLAN.md
3. docs/STATE.md
4. docs/PLAN.md
5. docs/CURRENT_TASK.md
