# کار جاری Price_bot

## کار جاری
- عنوان: تکمیل شواهد عملیاتی ضدفراموشی و بستن موارد باز؛ بدون تغییر خارج از محدوده و بدون اتکا به حافظه مکالمه.
- گیت پنج‌سندی fail-closed، اعتبار STATE، بودجه مطالعه و یکتایی/غیرخالی بودن CURRENT_TASK پیاده‌سازی شده است.
- Gateway پیش از credential/network گیت می‌شود؛ مسیر deterministic audit برای READ_ONLY/report/ledger مستقل از LLM موجود است.
- journal و recovery at-most-once، ثبت in_progress پیش از اجرا، offset پس از تعیین تکلیف، atomic state و fail-closed در state خراب.
- Bale inbound E2E-05 با update_id=65، message_id=2071، status=completed و offset=66 در مسیر deterministic read-only audit پردازش شد؛ مسیر عادی LLM/tool-call جداگانه اثبات نشده است.
- PR #83/#84: تزریق کامل context و CI روی تغییر اسناد مرجع؛ 109 و 110 تست موفق.
- PR #87/#88: اصلاح cron و syntax Watchdog؛ push bootstrap موفق.
- PR #89، #90 و #91 ادغام شدند؛ README/catalog و STATE/CURRENT_TASK همگام شدند؛ regression guardهای workflow inventory اضافه شدند؛ CI نهایی/post-merge runهای 50321808925 و 50322540663 هرکدام 113 تست/7 suite PASS.
- PR #91 با merge commit `cc5d2d247e126ad08cc9405f1c39fc8f65faf0d7` بسته شد. آزمون‌های ایزوله Gateway برای corrupt state، atomic write، ACK failure، interrupted request، failed delivery و timeout در CI موفق‌اند؛ state تولیدی دستکاری نشده است.
- Bale E2E-05 deterministic read-only audit با پنج سند، hash/char count، Health Monitor، report و ledger تأیید شد؛ مسیر عادی LLM/tool-call هنوز با این آزمون اثبات نشده است.
- schedule run 50321669487 برای automated_regime_paper.yml موفق شد؛ preflight، research و artifact upload PASS. سپس Bale workflow_run 50322031799 موفق شد؛ Health Monitor، artifact download، processing، PAPER report و state save PASS؛ daily digest طبق شرط روزانه skipped.
- فقط یک schedule event جدید بعد از توقف قبلی مشاهده شده؛ schedule مستقل Bale و Watchdog هنوز اثبات نشده‌اند. عدم فراموشی مطلق یا تبعیت تمام عامل‌های خارجی ادعا نمی‌شود.

## کار تکمیل‌شده
- گیت پنج‌سندی در entrypointهای عملیاتی و تشخیصی مشخص.
- Gateway پیش از credential/network گیت می‌شود؛ مسیر deterministic audit برای READ_ONLY/report/ledger مستقل از LLM موجود است.
- journal و recovery at-most-once، ثبت in_progress پیش از اجرا، offset پس از تعیین تکلیف، atomic state و fail-closed در state خراب.
- E2E عادی Bale-05 موفق.
- PR #83/#84: تزریق کامل context و CI روی تغییر اسناد مرجع؛ 109 و 110 تست موفق.
- PR #87/#88: اصلاح cron و syntax Watchdog؛ push bootstrap موفق.
- PR #89/#90/#91: رفع drift مستندات و افزودن regression guardها؛ ادغام؛ CI 113 تست/7 suite PASS.
- پوشش unit-level fault/recovery با state موقت و mock کامل و PASS؛ live fault-injection عمداً انجام نشده است.
- PAPER scheduled run=50321669487 و Bale workflow_run=50322031799 هر دو موفق؛ artifact/report/state save ثبت شدند.

## موارد باز
1. اجرای schedule مستقل bale_chat.yml و bale_schedule_watchdog.yml و چند اجرای schedule automated_regime_paper؛ فعلاً فقط یک schedule event جدید ثبت شده.
2. چند probe مستقل و متوالی Z.ai برای اثبات پایداری fallback؛ فقط read-only و بدون اجرای tool/dispatch.
3. اثبات مسیر عادی LLM/tool-call در عامل Bale و بارگذاری پنج سند در همان مسیر؛ E2E-05 فقط deterministic audit را پوشش می‌دهد.

## اقدام بعدی
- eventهای schedule سه workflow را از Actions API پایش کن؛ برای اثبات پایداری، چند اجرای مستقل در زمان‌های جداگانه لازم است. cron حدسی را تغییر نده.
- Z.ai را فقط با probeهای read-only و بدون اجرای tool یا dispatch، در چند اجرای مستقل ارزیابی کن؛ اگر provider invocation مجاز و در دسترس نیست، OPEN ثبت کن.
- عامل‌های خارجی را فقط از مسیر واقعی قابل‌اتصال و با آزمون receipt/hash/version ارزیابی کن؛ تا آن زمان compliant فرض نکن.
- state تولیدی را برای fault-injection دستکاری نکن؛ پوشش ایزوله unit tests موجود و PASS است.
