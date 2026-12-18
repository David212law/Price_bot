# معماری ساده‌شده مرکز فرماندهی Price_bot

## هدف
تفکیک مسئولیت‌ها برای کاهش coupling و سریع‌ترشدن عیب‌یابی، بدون تغییر رفتار عملیاتی، تضعیف کنترل‌های ایمنی یا ساخت موتور معاملاتی جدید.

## مرز مسئولیت‌ها

| جزء | مسئولیت واحد | خارج از مسئولیت |
|---|---|---|
| `scripts/bale_gateway.py` | دریافت پیام، اعتبارسنجی، deduplication، journal/offset، تحویل پاسخ و recovery | تصمیم‌گیری مدل، دسترسی مستقیم به مخزن، منطق معاملاتی |
| `scripts/control_center.py` | entrypoint، گیت پنج‌سندی، هماهنگی درخواست، کنترل سقف ابزار و اتصال ماژول‌ها | جزئیات HTTP، prompt formatting، fallback، گزارش جزئی |
| `scripts/control_center_context.py` | excerpt، fingerprint و ساخت brief محدود از اسناد اعتبارسنجی‌شده | I/O شبکه، تصمیم مجوز، اجرای ابزار |
| `scripts/control_center_providers.py` | HTTP Provider transport، safe error diagnostics، retry محدود، Groq/Nabeghe/Z.ai fallback و diagnostics | انتخاب workflow یا تغییر سیاست مجوز |
| `scripts/control_center_github.py` | GitHub read/search/status و dispatch فقط برای allowlist فعلی | API عمومی/دلخواه، write آزاد، shell یا Secret |
| `scripts/control_center_audit.py` | deterministic read-only audit، explicit request sequence و ذخیره/read-back گزارش | transport Provider یا دسترسی آزاد به GitHub |
| PAPER research | تحقیق و شبیه‌سازی مستقل | دریافت پیام Bale یا تصمیم‌گیری Control Center |

## پیاده‌سازی تکمیل‌شده

### مرحله 1 — context
- منطق pure ساخت excerpt، fingerprint و model brief به `control_center_context.py` منتقل شد.
- facadeهای import در coordinator حفظ شدند.
- CI run `50332581283`: 7 suite/113 tests PASS.

### مرحله 2 — Provider
- transport، خطاهای امن، retry/fallback و provider diagnostics در `control_center_providers.py` جمع شدند.
- سازگاری تست‌های monkeypatch حفظ شد؛ تست طبقه‌بندی خطاهای موقت افزوده شد.
- CI run `50333191251`: 7 suite/114 tests PASS.

### مرحله 3 — GitHub
- `github_request`، read/search/status و dispatch allowlist به `control_center_github.py` منتقل شدند.
- allowlistهای workflow و محدودیت read-only گسترش نیافتند.
- CI run `50333606838`: 7 suite/114 tests PASS.

### مرحله 4 — audit/report و coordinator
- deterministic audit، explicit sequence و report read-back به `control_center_audit.py` منتقل شدند.
- Provider diagnostics نیز در Provider module قرار گرفت.
- `control_center.py` از حدود 1064 خط به 331 خط کاهش یافت.
- CI run `50334525419`: 7 suite/114 tests PASS.
- CI نهایی روی آخرین head PR، run `50334839907`: 7 suite/114 tests PASS؛ compile control center و research engine PASS.

## کنترل‌های حفظ‌شده
- گیت پنج‌سندی، اعتبار/بودجه/انقضا، fail-closed و منع ادامه با اسناد نامعتبر.
- ثبت pre/post در action ledger، read-back گزارش و سازگاری facadeهای تست.
- Gateway at-most-once، journal، atomic state و recovery دست‌نخورده‌اند.
- PAPER-only، tool/workflow allowlist و جداسازی deterministic audit از مسیر عادی مدل حفظ شدند.

## خارج از محدوده و ممنوعیت‌ها
- `bale_gateway.py`، workflowها، cron/schedule، Secrets، provider settings و PAPER engine تغییر نکردند.
- هیچ provider live probe، workflow dispatch یا PAPER اجرا نشده است.
- حذف fail-closed، ledger، Gateway recovery یا allowlist ممنوع است.
- ادغام خودکار PR ممنوع؛ main فقط پس از بازبینی و تصمیم مالک جایگزین می‌شود.

## وضعیت نهایی
- مبنای main: `61ba6cfa054899c23f19c0742d96f3de3817cc6b`.
- شاخه: `refactor/control-center-modularization-20261218`.
- PR #94 باز، mergeable و دارای CI موفق است؛ main دست‌نخورده باقی مانده.
- اندازه فایل‌ها: coordinator=331، context=142، providers=408، GitHub=175، audit=263 خط.
