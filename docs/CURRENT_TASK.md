# کار جاری Price_bot

## کار جاری
- عنوان: پذیرش نهایی ضدفراموشی Bale و آماده‌سازی T3 اتصال عمومی/read-only.
- PR #100 با merge commit 7839e271691d4739c55e191f50ccb306ff44cf09 در main ادغام شد.
- CI run 50485444572: هفت suite با 17، 44، 11، 14، 9، 3 و 18 تست؛ مجموع 116 تست PASS؛ compile کنترل‌سنتر و موتور PAPER نیز PASS.
- project_document_source اکنون commit واقعی checkout را با git rev-parse HEAD می‌گیرد؛ پیش/پس خواندن اسناد، پیش از مدل و پیش از گزارش، commit و پنج fingerprint با هم تطبیق داده می‌شوند؛ هر تغییر باعث fail-closed می‌شود.
- READ_ONLY_CONTENT فقط نسبت به مخزن، اسناد و Workflow خواندنی است. offset و journal پیام Bale برای جلوگیری از replay در لایه تحویل ذخیره می‌شوند؛ این حالت strict read-only کل سامانه نیست.
- هیچ Gateway/poller، Workflow، secret، provider config، حساب، dispatch، PAPER یا سفارش در PR #100 تغییر/اجرا نشد.

## موارد تکمیل‌شده
- گیت پنج‌سندی fail-closed، fingerprint پیش/پس اقدام و ثبت ref/commit در دفتر.
- Gateway journal، atomic state و recovery at-most-once؛ آزمون‌های fault/recovery ایزوله در CI.
- PR #93: گزارش اصلاح‌شده E2E-04 در main؛ PR #98: قاعده ادغام مالک‌محور؛ PR #99: fingerprint شواهد؛ PR #100: سازگاری snapshot.
- CI PR #100: 116 تست/7 suite PASS؛ کد و نتیجه merge از main read-back شدند.

## موارد باز
1. یک پیام واقعی به همان Bale bot لازم است تا گزارش جدید، commit واقعی checkout و پنج fingerprint هم‌نسخه را در اجرای زنده ثابت کند؛ CI جایگزین این آزمون نیست.
2. مسیر عادی LLM/tool-call در Bale، ثبت مرحله فراخوانی و Provider/model واقعی هنوز پذیرش زنده نشده است.
3. چند probe مستقل Z.ai/Nabeghe و fallback؛ یک اجرای موفق کافی نیست.
4. cadence مستقل Bale، Watchdog و PAPER با چند run زمان‌بندی‌شده اثبات نشده است.
5. compliance عامل‌های خارجی با receipt/hash/version باز است؛ عدم فراموشی مطلق برای همه عامل‌ها تضمین‌پذیر نیست.
6. T1 ممیزی ابزارهای مستقل هنوز برای research/regime/validation/portfolio/execution شکاف‌های OPEN دارد؛ هیچ venue اتصال زنده PASS ندارد.

## اقدام بعدی
- ابتدا یک آزمون زنده با همان Bale bot و شناسه یکتای BALE-SNAPSHOT-20261219-01 انجام شود؛ گزارش باید ref/commit واقعی و پنج fingerprint را نشان دهد و با همان commit تطبیق کند.
- سپس T3 را فقط با داده عمومی و بدون credential خصوصی، به‌ترتیب Aster public market-data، Hyperliquid Info POST، KuCoin public market-data و Wallex public REST اجرا کن؛ برای هرکدام timestamp، schema، freshness، gaps و cross-check را ثبت کن.
- Yahoo Finance فقط cross-check تاخیری است؛ Activepieces فقط orchestration است، نه موتور بازار یا اتصال مستقیم اثبات‌شده ChatGPT.
- هیچ حساب، wallet، کلید خصوصی، سرویس پولی، تغییر Workflow یا PAPER اجرا نشود مگر پس از گیت و مجوز جداگانه مندرج در PROJECT_CONTROL.md و PROJECT_PLAN.md.
- پس از هر مرحله، پنج سند مرجع را از main دوباره بخوان و action_ledger را پیش/پس تکمیل کن.
