# کار جاری Price_bot

## کار جاری
- اولویت مالک: تثبیت مدیر اجرایی کم‌کد، سپس اتصال مرحله‌ای ابزارهای آماده و رایگان. مدیر ChatGPT با عنوان «مدیر اجرایی Price_bot» پیکربندی شده اما PAUSED است؛ هیچ ابزار برنامه‌نویس/بازبین جدیدی متصل یا آزموده نشده است. شرح: docs/EXECUTIVE_MANAGER.md.
- PR #109 با squash merge در main ادغام شد: c8fe5d325baed7a19bc8e80daa224a7e074716c5. چهار workflow اجرایی/تشخیصی به .github/workflows/_disabled منتقل و scripts/groq_agent.py به archive/disabled_agents منتقل شد؛ حذف دائمی انجام نشد.
- وضعیت نهایی Workflowها: bale_chat.yml=disabled_manually؛ control_center_tests.yml=active فقط برای PR/manual و بدون schedule؛ ai-review.yml، automated_regime_paper.yml، bale_schedule_watchdog.yml و groq_no_tools_check.yml از ریشه workflows حذف و در آرشیو نگهداری می‌شوند.
- CI نهایی PR: run 50613902821 PASS؛ شکست‌های میانی 50613541617 و 50613881382 با همسان‌سازی Health Monitor و regression tests برطرف شدند.
- اختیار پایدار مالک: ایجنت نگهداری خودکار فقط برای ضدفراموشی/نظارت/سلامت/کنترل‌سنتر/Gateway و تست مستقیم، مجاز به اصلاح در شاخه مستقل، PR و ادغام خودکار PR خودش پس از عبور کامل از دروازه‌های PROJECT_CONTROL.md بند 11 است؛ bale_chat.yml خارج از اختیار است. هیچ PR دیگران یا trading/PAPER/strategy/venue/secrets/permissions/account/cost مجاز نیست.
- عنوان: تثبیت مدیر اجرایی کم‌کد و انتخاب ابزارهای آماده رایگان؛ T3/Wallex/Bale E2E فعلاً کارهای قبلی و خارج از اولویت جاری هستند.
- PR #102 در main ادغام شد: 7f354c8e94cf54603f88eb40c2a250bb31d8623f؛ CI run 50493982869 با 123 تست/7 suite و compile PASS.
- ضدفراموشی: گزارش عادی دارای ref/commit، پنج fingerprint، مدل/provider و کنترل snapshot است؛ read-only preflight بدون نوشتن، skip کردن repo commit و cache بیرون git برای offset، action_ledger و reporter watermark پیاده شده است.
- اتصال عمومی داده چهار venue در pipeline موجود مشاهده شد: run 50447741320 موفق؛ Aster/Hyperliquid/KuCoin با CCXT و Wallex با REST، 4h candles دریافت کردند.
- P2 branch work/p2-data-integrity-2026-12-11، run 48865483217: Aster/Hyperliquid/KuCoin spot+futures چهار بازار 1500 bar، gap=0؛ Wallex دو بازار 481 bar پیوسته، یک gap تاریخی 8h، 1019 bar trim، fee و volume unit UNVERIFIED؛ 0 data failure. PASS_WITH_WARNINGS؛ branch ادغام نشده.
- P2 refresh branch work/p2-data-integrity-2026-12-19 از main ساخته شد و پنج فایل P2 کپی شدند؛ push از GitHub connector اجرای workflow را فعال نکرد، بنابراین این branch آزمون‌نشده و ادغام‌نشده است.
- Yahoo Finance BTC-USD/ETH-USD از Windsor.ai متصل است؛ pull read-only با 1660 ردیف، 829 close معتبر برای هر نماد، data_fetched_at=2026-12-19T13:48:06Z و cache_age خالی. خروجی timestamp هر bar را ندارد، پس cross-check هم‌زمان هنوز PASS نیست.
- main run 50447741320 در Wallex آخرین candle=05:00Z در run 05:16Z و fee proxy=0.0006 داشت؛ bar ممکن است ناقص/ناهم‌تراز باشد. Wallex تا اثبات adapter P2، PASS نیست.
- اتصال چهار venue از مسیر GitHub Actions runtime است؛ اتصال مستقیم venue به ChatGPT plugin/API در این نشست وجود ندارد.
- T3 کامل OPEN است: freshness/gap/rate-limit، cross-check timestamp-aligned و fee/volume Wallex باید شواهد بگیرند. آزمون زنده Bale/cache پس از ادغام نیز هنوز ثبت نشده است.
- هیچ workflow dispatch، PAPER جدید، سفارش واقعی، secret، credential یا اتصال حساب در این بررسی اجرا نشده است.

## موارد تکمیل‌شده
- گیت پنج‌سندی fail-closed، snapshot consistency و report evidence.
- PR #102 در main؛ CI 123 تست/7 suite PASS.
- public market data read در pipeline برای هر چهار venue؛ P2 quality branch PASS_WITH_WARNINGS با 6 بازار.
- Yahoo Finance BTC/ETH read-only connector موجود و داده دریافت شد.
- Gateway journal، atomic state و recovery at-most-once؛ read-only cache برای offset، ledger و reporter watermark.

## موارد باز
- PR #104 با squash merge در main ادغام شد: commit ea36118c17fbb6e5c5495ad6b76cff9485efe244؛ CI نهایی روی head c2db6a7b33bcf8aea75ac60fd7f0d39151084578، run 50514780898، 123/123 تست و compile PASS. تفویض تعمیر/ادغام خودکار محدود در PROJECT_CONTROL بندهای 7، 8 و 11 ثبت شد.
- اتوماسیون موجود به «نگهداری خودکار Price_bot» تغییر نام و prompt آن با گیت پنج‌سندی، اصلاح شاخه‌ای و auto-merge فقط برای PR خود ایجنت پس از همه گیت‌ها به‌روزرسانی شد؛ فعال، روزانه 19:00 Europe/Berlin.
- Hookdeck source price-bot-ci رویداد workflow_run_completed را دریافت می‌کند؛ در آخرین بررسی subscription و connection فعال صفر بود، بنابراین Hookdeck event subscription جداگانه هنوز فعال نیست.
- CI PR #104: run نخست 50514392192 به علت docs/PLAN.md=5134 در برابر سقف 4500 شکست خورد؛ تغییر افزوده حذف شد. اجرای اصلاح‌شده 50514544530 موفق شد: compile و هر 7 suite با 17+45+14+14+9+3+21=123 تست PASS.
1. آزمون زنده همان Bale bot پس از ادغام برای اثبات read-only بدون repo commit و حفظ cache.
2. تکمیل T3: timestamp/schema/freshness/gap/rate-limit و cross-check مستقل؛ حل fee/history warningهای Wallex بدون حدس.
3. بررسی P2 refresh branch و اجرای proof workflow از طریق push مجاز؛ branch فعلی بدون run است.
4. T1/T4 ابزارهای مستقل research/regime/validation/portfolio همچنان باز.

## اقدام بعدی
- مدیر اجرایی را PAUSED نگه دار؛ مأموریت، حدود اختیار، گزارش و معیار پذیرش آن را تثبیت کن. تا زمان تأیید مالک، هیچ ابزار جدیدی متصل یا workflow اجرایی فعال نشود.
- سپس فقط یک ابزار آماده برنامه‌نویس را با سهمیه رایگان و دسترسی حداقلی بررسی و متصل کن؛ بعد از آزمون مستقل، بازبین جداگانه اضافه شود. هزینه یا billing نامعلوم = توقف امن.
- control_center_tests.yml تنها CI guard باقی بماند؛ workflowهای آرشیوی فقط با PR مستقل و نیاز اثبات‌شده قابل بازگردانی هستند.
- پنج سند مرجع پیش از هر اقدام دوباره از main خوانده شوند؛ PAPER ONLY و ممنوعیت معامله واقعی/برداشت/تغییر مجوز حساب پابرجاست.
