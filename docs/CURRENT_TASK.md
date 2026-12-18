# کار جاری Price_bot

## کار جاری
- عنوان: تکمیل ممیزی ضدفراموشی؛ هم‌راستاسازی مستندات معماری و اثبات لایونِس Watchdog و تبعیت عامل‌ها.
- گیت مشترک پنج‌سندی fail-closed، اعتبار STATE، بودجه مطالعه و یکتایی/غیرخالی بودن CURRENT_TASK پیاده‌سازی شده است.
- PR #77/#79/#80/#83/#84 ادغام شدند؛ CI به‌ترتیب 102/103/107/109/110 تست را PASS کرد؛ regression تزریق کامل STATE/PLAN/CURRENT_TASK به prompt PASS است.
- PR #87/#88 ادغام شدند؛ cron Watchdog برابر 4/5 * * * * است؛ push bootstrap run 50273393279 موفق شد.
- Bale schedule run 50275238284 در 10:22:08Z موفق بود؛ این اجرای Bale AI Control Center است، نه Watchdog. اجرای schedule مستقل Watchdog هنوز اثبات نشده است.
- ممیزی جدید drift مستندات را یافت: README و WORKFLOW_CATALOG قدیمی بودند؛ اصلاح آن‌ها و regression test برای تطبیق با EXPECTED_WORKFLOWS در PR #89 در حال انجام است.
- هیچ ادعای رفع کامل فراموشی یا تبعیت تمام مدل‌ها/عامل‌های خارجی مجاز نیست؛ هدف، fail-closed و عدم اتکا به حافظه مکالمه است.

## کار تکمیل‌شده
- گیت پنج‌سندی در entrypointهای عملیاتی و تشخیصی مشخص.
- Gateway پیش از credential/network گیت می‌شود؛ مسیر deterministic audit برای READ_ONLY/report/ledger مستقل از LLM موجود است.
- journal و recovery at-most-once، ثبت in_progress پیش از اجرا، offset پس از تعیین تکلیف، atomic state و fail-closed در state خراب.
- E2E عادی Bale-05 با شواهد update_id=65، message_id=2071، status=completed، offset=66 موفق.
- PR #83/#84: تزریق کامل context و CI روی تغییر اسناد مرجع؛ 109 و 110 تست موفق.
- PR #87/#88: اصلاح cron و syntax Watchdog؛ push bootstrap موفق.
- Bale schedule run 50275238284: Health Monitor، Gateway، daily digest و state save موفق.

## موارد باز
1. CI run 50319076706 برای PR #89 موفق شد: 111 تست در 7 suite، شامل regression test جدید. CI پیگیری run 50319272082 نیز موفق شد: 111 تست در 7 suite، شامل regression test جدید؛ PR برای review آماده است.
2. اجرای schedule event مستقل برای خود Bale Poller Schedule Watchdog؛ push bootstrap یا schedule خود Bale جایگزین آن نیست. علت عدم اجرای schedule قطعی نیست.
3. چند probe مستقل و متوالی Z.ai برای اثبات پایداری fallback.
4. fault-injection بازیابی interrupted فقط در محیط ایزوله؛ state تولیدی دستکاری نشود.
5. اثبات بارگذاری پنج سند در هر عامل خارجی؛ تا زمان آزمون همان عامل، compliance آن OPEN است.

## اقدام بعدی
- CI پیگیری پس از آخرین تغییرات مستندات را بررسی کن؛ خطاها را فقط در محدوده مستندات و تست رفع کن و پس از موفقیت، PR را برای review نگه دار؛ merge فقط طبق مجوز صریح مالک.
- schedule event و job/log اجرای خود Watchdog را از GitHub Actions پایش کن؛ تغییرات cron حدسی بیشتری انجام نده.
- Z.ai را فقط با probeهای read-only و بدون اجرای tool یا dispatch، در چند اجرای مستقل ارزیابی کن.
- عامل‌های خارجی را فقط از مسیرهای واقعی قابل‌اتصال و با آزمون receipt/hash/version ارزیابی کن؛ تا آن زمان آن‌ها را compliant فرض نکن.
- هیچ‌گاه state تولیدی را برای fault-injection دستکاری نکن؛ تست‌ها را ایزوله نگه دار.
