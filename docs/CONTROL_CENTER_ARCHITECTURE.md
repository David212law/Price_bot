# معماری و ساده‌سازی مرکز فرماندهی Price_bot

## هدف
کاهش پیچیدگی نگهداری و عیب‌یابی، بدون تغییر رفتار عملیاتی، تضعیف کنترل‌های ایمنی یا ساخت موتور معاملاتی جدید. این سند نقشه‌ی هدف است؛ اجزای هر مرحله فقط پس از آزمون و بررسی جداگانه جایگزین می‌شوند.

## مرز مسئولیت‌ها

| جزء | مسئولیت واحد | خارج از مسئولیت |
|---|---|---|
| `scripts/bale_gateway.py` | دریافت پیام، اعتبارسنجی ورودی، deduplication، journal/offset، تحویل پاسخ | تصمیم‌گیری مدل، دسترسی مستقیم به مخزن، منطق معاملاتی |
| `scripts/control_center.py` | هماهنگی درخواست، اجرای گیت پروژه، انتخاب مسیر مجاز، کنترل سقف ابزار، ثبت نتیجه و گزارش | جزئیات HTTP ارائه‌دهنده، قالب‌بندی prompt، اجرای آزاد shell |
| `scripts/control_center_context.py` | ساخت context محدود و fingerprint از پنج سندی که قبلاً خوانده و اعتبارسنجی شده‌اند | خواندن شبکه‌ای اسناد، تصمیم مجوز، نوشتن/اجرای ابزار |
| لایه Provider (مرحله بعد) | یک قرارداد درخواست/پاسخ، timeout/retry محدود، ثبت امن provider/model/error | انتخاب ابزار یا تغییر سیاست مجوز |
| آداپتور GitHub (مرحله بعد) | فقط عملیات allowlist شده و schemaهای مشخص | دسترسی عمومی/دلخواه به API یا Secret |
| پژوهش PAPER | اجرای تحقیق و شبیه‌سازی مستقل از ورودی Bale | دریافت پیام یا تصمیم‌گیری مرکز فرماندهی |

## وضعیت پیاده‌سازی

### مرحله 1 — جداسازی context (PASS)
- انتقال منطق pure مربوط به excerpt، fingerprint و ساخت brief به `control_center_context.py`.
- حفظ نام‌های import شده در `control_center.py` برای سازگاری آزمون‌ها و فراخواننده‌های موجود.
- بدون تغییر متن prompt، اندازه بودجه، ترتیب خواندن پنج سند، provider، ابزارها، workflow، Gateway یا مسیر PAPER.
- معیار پذیرش: CI run `50332581283`؛ 7 suite/113 tests PASS.

### مرحله 2 — جداسازی Provider (PASS)
- استخراج transport و fallbackها به ماژول مستقل با قرارداد ورودی/خروجی واحد.
- حفظ رفتار فعلی تا وقتی تست‌های قراردادی برای Groq، Nabeghe و Z.ai و تمام شرایط fallback پاس شوند.
- تست‌های موجود که monkeypatch می‌کنند باید بدون حذف/تضعیف پوشش حفظ شوند.
- هیچ probe زنده یا تغییر Secret انجام نشد. CI run `50333191251`؛ 7 suite/114 tests PASS. یک تست طبقه‌بندی خطاهای موقت نیز اضافه شد.

### مرحله 3 — جداسازی GitHub tool adapter (PASS)
- جداسازی read/search/status/dispatch allowlist در ماژول مستقل.
- dispatch همچنان فقط همان workflowهای مجاز و PAPER/test باقی می‌ماند؛ عملیات نوشتن مخزن و shell اضافه نمی‌شود.
- fail-closed و ثبت پیش/پس از اقدام حفظ شدند. CI run `50333606838`؛ 7 suite/114 tests PASS.

### مرحله 4 — کوچک‌سازی هماهنگ‌کننده (PASS)
- پس از استخراج و آزمون مراحل قبل، `control_center.py` به entrypoint هماهنگ‌کننده تبدیل شد؛ اکنون 331 خط در برابر حدود 1064 خط قبل از بازطراحی.
- توالی پنج‌سندی، ثبت ledger، سقف سه tool call، گزارش، و جداسازی deterministic audit از مسیر عادی مدل حفظ شوند.

## ممنوعیت‌های بازطراحی
- حذف یا تضعیف گیت پنج‌سندی، fail-closed، action ledger، Gateway at-most-once، atomic state یا recovery.
- تغییر `bale_chat.yml`، Watchdog، scheduleها، credentialها، Secretها، provider settings یا مسیر PAPER در این بازطراحی.
- ادغام خودکار PR؛ جایگزینی main پیش از CI کامل و بازبینی diff ممنوع است.
- هر تغییر رفتار، حذف workflow یا تغییر مسیر عملیاتی باید در اقدام جداگانه با مجوز مستقل بررسی شود.

- audit/report و provider diagnostics نیز جدا شدند؛ CI run `50334525419` با 7 suite/114 tests PASS. هیچ workflow، Gateway، Secret یا PAPER تغییر نکرد.

## وضعیت اثبات
- خط مبنا: main در commit `61ba6cfa054899c23f19c0742d96f3de3817cc6b`.
- اندازه مشاهده‌شده پیش از جداسازی: `control_center.py` حدود 1064 خط؛ `bale_gateway.py` حدود 250 خط.
- مرحله 1 فقط استخراج کد خالص و بدون اثر جانبی است؛ تا پایان CI وضعیت آن تأییدنشده است.
