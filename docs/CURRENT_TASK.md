# کار جاری Price_bot

## کار جاری
- عنوان: بستن موارد باز ضدفراموشی با شواهد عملیاتی؛ بدون تغییر خارج از محدوده و بدون اتکا به حافظه مکالمه.
- گیت پنج‌سندی fail-closed، اعتبار STATE، بودجه مطالعه و یکتایی/غیرخالی بودن CURRENT_TASK پیاده‌سازی شده است.
- Gateway پیش از credential/network گیت می‌شود؛ مسیر deterministic audit برای READ_ONLY/report/ledger مستقل از LLM موجود است.
- journal و recovery at-most-once، ثبت in_progress پیش از اجرا، offset پس از تعیین تکلیف، atomic state و fail-closed در state خراب.
- E2E عادی Bale-05 با شواهد update_id=65، message_id=2071، status=completed، offset=66 موفق.
- PR #83/#84: تزریق کامل context و CI روی تغییر اسناد مرجع؛ 109 و 110 تست موفق.
- PR #87/#88: اصلاح cron و syntax Watchdog؛ push bootstrap موفق.
- PR #89 ادغام شد: merge commit e49ff38351c233de2810ed08da0d6abf21d47335؛ README/catalog همگام شدند و regression guardهای workflow inventory اضافه شدند؛ CI نهایی 50321202235 با 113 تست/7 suite PASS؛ read-back از main موفق.
- هیچ ادعای رفع کامل فراموشی یا تبعیت تمام مدل‌ها/عامل‌های خارجی مجاز نیست؛ هدف fail-closed، بازیابی قابل‌ممیزی و عدم اتکا به حافظه مکالمه است.

## کار تکمیل‌شده
- گیت پنج‌سندی در entrypointهای عملیاتی و تشخیصی مشخص.
- Gateway پیش از credential/network گیت می‌شود؛ مسیر deterministic audit برای READ_ONLY/report/ledger مستقل از LLM موجود است.
- journal و recovery at-most-once، ثبت in_progress پیش از اجرا، offset پس از تعیین تکلیف، atomic state و fail-closed در state خراب.
- E2E عادی Bale-05 موفق.
- PR #83/#84: تزریق کامل context و CI روی تغییر اسناد مرجع؛ 109 و 110 تست موفق.
- PR #87/#88: اصلاح cron و syntax Watchdog؛ push bootstrap موفق.
- PR #89: رفع drift README/catalog و سه regression guard؛ merge شد و main از نو خوانده شد؛ 113 تست/7 suite PASS.

## موارد باز
1. schedule event برای سه workflow فعال؛ آخرین schedule run 50275238284 در 10:22:08Z؛ بعد از 10:22:50Z هیچ run جدیدی مشاهده نشد. علت actor/platform نامشخص است و endpoint تنظیمات Actions از connector در دسترس نبود.
2. چند probe مستقل و متوالی Z.ai برای اثبات پایداری fallback؛ فقط read-only و بدون اجرای tool/dispatch.
3. fault-injection بازیابی interrupted فقط در محیط ایزوله؛ state تولیدی دستکاری نشود.
4. اثبات بارگذاری پنج سند در هر عامل خارجی؛ تا زمان آزمون، compliance آن OPEN است.

## اقدام بعدی
- eventهای schedule سه workflow را از Actions API پایش کن؛ اگر همچنان صفر بود، بدون تغییر cron حدسی، علت actor/platform را فقط با مدرک GitHub ثبت کن. تنظیمات Actions باید از endpoint/سطحی که دسترسی مجاز دارد بررسی شود.
- Z.ai را فقط با probeهای read-only و بدون اجرای tool یا dispatch، در چند اجرای مستقل ارزیابی کن؛ اگر provider invocation مجاز و در دسترس نیست، OPEN ثبت کن.
- عامل‌های خارجی را فقط از مسیر واقعی قابل‌اتصال و با آزمون receipt/hash/version ارزیابی کن؛ تا آن زمان compliant فرض نکن.
- هیچ‌گاه state تولیدی را برای fault-injection دستکاری نکن؛ تست‌ها را ایزوله نگه دار.
