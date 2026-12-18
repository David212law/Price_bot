# کار جاری Price_bot

## کار جاری
- عنوان: تکمیل ممیزی ضدفراموشی با تمرکز بر بازیابی scheduleهای GitHub و اثبات تبعیت عامل‌ها.
- گیت مشترک پنج‌سندی fail-closed، اعتبار STATE، بودجه مطالعه و یکتایی/غیرخالی بودن CURRENT_TASK پیاده‌سازی شده است.
- PR #77/#79/#80/#83/#84 ادغام شدند؛ CI به‌ترتیب 102/103/107/109/110 تست را PASS کرد؛ regression تزریق کامل STATE/PLAN/CURRENT_TASK به prompt PASS است.
- PR #87/#88 ادغام شدند؛ cron Watchdog برابر 4/5 * * * * است؛ push bootstrap run 50273393279 موفق شد.
- Bale schedule run 50275238284 در 10:22:08Z موفق بود؛ اما Actions API نشان می‌دهد بعد از 10:22:50Z هیچ schedule event برای هیچ workflow ثبت نشده است.
- سه workflow زمان‌بندی‌شده (Bale poller، Watchdog، PAPER research) در GitHub همچنان state=active هستند؛ بنابراین مشکل به Watchdog تنها محدود نیست. علت actor/platform هنوز مشخص نیست.
- README و WORKFLOW_CATALOG با پنج workflow فعال همگام شدند. regression testها وجود هر پنج مسیر، نبود ادعای غیرفعال‌بودن Watchdog و تطبیق فایل‌های واقعی workflow در checkout با EXPECTED_WORKFLOWS را کنترل می‌کنند؛ CI run=50320978541 روی head=f572ef7a10f127134c4580c673c18e7f8922883d موفق شد: 113 تست در 7 suite، هر دو تست جدید PASS.
- هیچ ادعای رفع کامل فراموشی یا تبعیت تمام مدل‌ها/عامل‌های خارجی مجاز نیست؛ هدف، fail-closed و عدم اتکا به حافظه مکالمه است.

## کار تکمیل‌شده
- گیت پنج‌سندی در entrypointهای عملیاتی و تشخیصی مشخص.
- Gateway پیش از credential/network گیت می‌شود؛ مسیر deterministic audit برای READ_ONLY/report/ledger مستقل از LLM موجود است.
- journal و recovery at-most-once، ثبت in_progress پیش از اجرا، offset پس از تعیین تکلیف، atomic state و fail-closed در state خراب.
- E2E عادی Bale-05 با شواهد update_id=65، message_id=2071، status=completed، offset=66 موفق.
- PR #83/#84: تزریق کامل context و CI روی تغییر اسناد مرجع؛ 109 و 110 تست موفق.
- PR #87/#88: اصلاح cron و syntax Watchdog؛ push bootstrap موفق.
- PR #89 branch: اصلاح README/catalog و سه regression guard؛ CI run=50320978541 موفق؛ 113 تست/7 suite، دو تست جدید PASS.

## موارد باز
1. schedule event برای هر یک از سه workflow فعال؛ آخرین schedule run مشاهده‌شده 50275238284 و پس از 10:22:50Z هیچ run ثبت نشده. علت قطعی اعلام نشود.
2. PR #89 هنوز open است؛ merge فقط طبق سیاست مخزن و تأیید صریح مالک.
3. چند probe مستقل و متوالی Z.ai برای اثبات پایداری fallback.
4. fault-injection بازیابی interrupted فقط در محیط ایزوله؛ state تولیدی دستکاری نشود.
5. اثبات بارگذاری پنج سند در هر عامل خارجی؛ تا زمان آزمون همان عامل، compliance آن OPEN است.

## اقدام بعدی
- دیگر cron را حدسی تغییر نده؛ eventهای schedule سه workflow را از Actions API پایش کن. اگر همچنان صفر ماند، علت actor/platform را فقط با مدرک GitHub ثبت کن؛ در صورت نیاز بررسی وضعیت actor/Actions settings باید از حساب مالک انجام شود.
- پس از تکمیل CI نهایی، PR #89 را طبق سیاست merge مخزن و مجوز صریح مالک ادغام کن؛ سپس پنج سند و تمام فایل‌های تغییرکرده را از main read-back کن.
- Z.ai را فقط با probeهای read-only و بدون اجرای tool یا dispatch، در چند اجرای مستقل ارزیابی کن.
- عامل‌های خارجی را فقط از مسیرهای واقعی قابل‌اتصال و با آزمون receipt/hash/version ارزیابی کن؛ تا آن زمان آن‌ها را compliant فرض نکن.
- هیچ‌گاه state تولیدی را برای fault-injection دستکاری نکن؛ تست‌ها را ایزوله نگه دار.
