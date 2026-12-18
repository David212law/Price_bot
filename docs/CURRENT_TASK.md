# کار جاری Price_bot

## کار جاری
- عنوان: ساده‌سازی مرحله‌ای و بدون تغییر رفتار مرکز فرماندهی.
- مجوز: درخواست صریح مالک برای ساده‌سازی ایجنت؛ فقط تغییرات کوچک، برگشت‌پذیر و در شاخه آزمایشی. merge خودکار ممنوع.
- مبنای main: `61ba6cfa054899c23f19c0742d96f3de3817cc6b`.
- پنج سند مرجع مستقیماً از main در آغاز اقدام خوانده شدند؛ گیت پنج‌سندی، PAPER-only و محدودیت‌های مالکیت/تأیید رعایت می‌شوند.
- تشخیص: `scripts/control_center.py` چند مسئولیت (context، provider، ابزار GitHub، orchestration و گزارش) را در یک فایل دارد؛ `scripts/bale_gateway.py` ورودی مستقل پیام و recovery است و در این بازطراحی دست‌نخورده می‌ماند.
- شاخه آزمایشی: `refactor/control-center-modularization-20261218`.
- مرحله 1 در این شاخه: استخراج pure context builder به `scripts/control_center_context.py` با حفظ importهای سازگار؛ CI run `50332581283` با 113 تست PASS شد.
- مرحله 2 تکمیل شد: Provider adapter در `scripts/control_center_providers.py`؛ CI run `50333191251` با 7 suite/114 tests PASS. تست‌های موجود monkeypatch/fallback حفظ شدند و آزمون خطای موقت اضافه شد.
- مرحله 3 جاری: جداسازی GitHub tool adapter؛ allowlistها و قرارداد ابزار بدون گسترش.
- نقشه هدف و مراحل 1 تا 4 در `docs/CONTROL_CENTER_ARCHITECTURE.md` است.

## موارد تکمیل‌شده
- پنج سند از main خوانده شد؛ fingerprintها و وضعیت مبنا برای این اقدام ثبت شدند.
- شاخه آزمایشی از main ایجاد شد.
- نقشه مسئولیت‌ها و مراحل ساده‌سازی تدوین شد.

## موارد باز
1. مرحله 1 پاس شد: CI run `50332581283` با 7 suite/113 tests موفق.
2. مرحله 3: استخراج GitHub adapter با حفظ read/search/status/dispatch allowlist و تست‌ها.
3. مرحله 4: نازک‌سازی coordinator پس از PASS مرحله 3؛ PR #94 باز و main بدون تغییر است.
3. مرحله 2 (Provider adapter)، مرحله 3 (GitHub adapter) و مرحله 4 (نازک‌سازی coordinator) هنوز اجرا نشده‌اند.
4. آزمون واقعی LLM/tool-call Bale، پایداری providerها، scheduleها و compliance عامل خارجی همچنان موضوعات جدا و OPEN هستند.

## اقدام بعدی
- اجرای CI شاخه/PR و بررسی نتیجه هر job؛ اگر شکست خورد، اصلاح فقط در همین مرحله و اجرای مجدد.
- پس از PASS، بررسی diff و گزارش شواهد؛ merge خودکار انجام نشود.
- مراحل بعدی ساده‌سازی را فقط پس از پاس‌شدن مرحله قبل، در همان محدوده و بدون تغییر Gateway/PAPER/Secrets ادامه بده.
