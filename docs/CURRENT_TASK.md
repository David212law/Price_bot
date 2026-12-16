# کار جاری Price_bot

## کار جاری
- عنوان: آزمون read-only گیت مشترک پنج سند پس از ادغام PR #41.
- هدف: اثبات اینکه محیط عملیاتی واقعی نیز اسناد مرجع را از checkout جاری می‌خواند و در نقص سند fail-closed متوقف می‌شود.
- مرجع: PR #41 ادغام شد؛ merge commit `3d88e16a87f57f9d4a325151a27b7df36b63d3c6`.
- CI: run `49896848654` روی head `9f17e7ed358297e4fc96fd89c2231109548169e0` موفق؛ شش مجموعه آزمون، 66 تست موفق.
- read-back پس از ادغام: پنج سند مرجع و تابع مشترک `scripts/project_control.py` از main خوانده شدند.
- پوشش کد: control_center، health_monitor، trade_reporting_agent و automated_regime_paper به گیت مشترک متصل‌اند.
- آزمون Bale پیشین: گزارش READ_ONLY_CONTENT غیرخالی و اندازه اسناد با main همخوان بود؛ تطبیق SHAها انجام نشده و offset در Gateway همچنان نوشته می‌شود؛ STRICT_READ_ONLY نیست.
- محدوده فعلی: فقط طراحی/آزمون read-only پس از ادغام؛ هیچ workflow dispatch، PAPER run، سفارش، عملیات صرافی، پیام Bale یا تغییر gateway مجاز نیست مگر با تأیید جداگانه.
- ACT-20261216-015 در PROJECT_CONTROL ثبت شده است؛ این PR فقط STATE و CURRENT_TASK و دفتر اقدام را همگام می‌کند.

## کار تکمیل‌شده
- PR #31: اسناد ضدفراموشی؛ merge `b793bed2a543ad63f464a230389560e9d628ca2f`.
- PR #32: گیت مطالعه پنج سند در کنترل‌سنتر؛ merge `cf3dbca963596453624abd4b29a613cb19cd3d66`.
- PR #37: بودجه مقاوم خلاصه پنج سند؛ merge `52fe3e3d9a9742af1d13336f0319454db562a214`.
- PR #38: همگام‌سازی وضعیت؛ merge `2c14797254f638601792821f32d17b02e51e5dcf`.
- PR #39: READ_ONLY_CONTENT؛ merge `ccec4756a2d7fe18dc7edf12679589c7df9cd2f2`.
- PR #40: همگام‌سازی اسناد؛ merge `dfbea76ba29cfe5b3f33495c2dec765a94d3c167`.
- PR #41: گیت مشترک چهار entrypoint؛ merge `3d88e16a87f57f9d4a325151a27b7df36b63d3c6`؛ CI موفق.

## موارد باز
1. آزمون read-only پس از ادغام در Bale؛ باید offset-writing محدودیت READ_ONLY_CONTENT صریحاً رعایت شود.
2. طراحی مستقل STRICT_READ_ONLY و offset پایدار؛ نیازمند مجوز جداگانه برای تغییر Gateway/Workflow.
3. اثبات تبعیت هر ابزار یا عامل خارجی به‌صورت مستقل؛ فایل راهنما یا CI به‌تنهایی تضمین نیست.
4. ممیزی ابزارهای مستقل T1؛ بدون نصب، خرید، اتصال حساب یا اجرای PAPER.

## اقدام بعدی
ابتدا پروتکل آزمون read-only پس از ادغام را بررسی و محدودیت نوشتن offset را به مالک یادآوری کن؛ تا دریافت تأیید صریح برای پیام Bale یا تغییر محیط عملیاتی، هیچ اجرای زنده‌ای انجام نده.
