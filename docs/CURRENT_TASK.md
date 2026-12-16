# کار جاری Price_bot

## کار جاری
- عنوان: تکمیل گیت مشترک مطالعه اجباری پنج سند برای تمام مسیرهای اجرایی Price_bot.
- هدف: جلوگیری از هرگونه اجرای تحلیل، health check، گزارش PAPER یا چرخه PAPER بدون خواندن و اعتبارسنجی پنج سند مرجع از checkout جاری.
- مرجع: PR #40 در main ادغام شده است؛ merge commit `dfbea76ba29cfe5b3f33495c2dec765a94d3c167`؛ CI run `49892925389` موفق.
- آزمون Bale: کاربر گزارش خروجی READ_ONLY_CONTENT را ارسال کرد؛ پاسخ غیرخالی و اندازه کاراکتری پنج سند با اندازه فایل‌های فعلی main منطبق است. SHA-256های گزارش هنوز مستقل تطبیق نشده‌اند؛ offset در Gateway همچنان نوشته می‌شود؛ STRICT_READ_ONLY نیست.
- یافته ممیزی: کنترل‌سنتر پیش از این تابع کامل پنج‌سندی داشت؛ health_monitor.py، trade_reporting_agent.py و automated_regime_paper.py به‌صورت مستقل وارد اجرا می‌شدند و گیت مشترک را فراخوانی نمی‌کردند.
- محدوده فعلی: شاخه `fix/universal-project-study-gate-20261216`؛ استخراج تابع مشترک در `scripts/project_control.py` و اتصال آن به کنترل‌سنتر، health monitor، گزارش‌دهنده PAPER و entrypoint موتور PAPER؛ تست‌های fail-closed و همگام‌سازی اسناد.
- محدوده محافظت‌شده: `scripts/bale_gateway.py`، `.github/workflows/bale_chat.yml` و `.github/workflows/automated_regime_paper.yml` تغییر نمی‌کنند. هیچ Secret، credential، حساب، webhook یا تنظیم محیطی تغییر نمی‌کند.
- مجوز: تأیید مالک برای اصلاح ریشه‌ای در شاخه و PR و اجرای CI؛ merge نیازمند تأیید جداگانه مالک است.
- شواهد پیش از اقدام: پنج سند از main خوانده شدند؛ blobها: PROJECT_CONTROL `47b38b947aaab6a07c733d60861e616c5bed5ab8`، PROJECT_PLAN `1ea5618b4e7a77ae1c4dab7f50a3daf752c9ce18`، STATE `8d9ef2bd63f7844f406718025c530499dbc202c5`، PLAN `740516dd5936f742073bd225817610daa6f53db8`، CURRENT_TASK `bbdc2c549852e1a7db63f17c58442e7f95416824`.
- ACT-20261216-014 در PROJECT_CONTROL ثبت شده است؛ CI run `49896623223` با job `153771603552` روی head `0b9ba34ab739ac63508bb9b4598fee7cc74edfb5` موفق شد؛ PR #41 باز و Draft است؛ merge فقط پس از تأیید جداگانه مالک.
- معیار پذیرش: گیت مشترک باید نبود/خالی/ناخوانا/منقضی/متناقض بودن هر سند را fail-closed متوقف کند؛ همه entrypointهای اجرایی پیش از شبکه، گزارش یا نوشتن state آن را فراخوانی کنند؛ تست‌های مسیرهای چهارگانه در CI موفق شوند.
- ایمنی: بدون workflow dispatch، PAPER run، سفارش، عملیات صرافی، پیام Bale یا تغییر gateway/workflow.

## کار تکمیل‌شده
- PR #31: اسناد حافظه و دستورالعمل شروع جلسه؛ merge commit `b793bed2a543ad63f464a230389560e9d628ca2f`.
- PR #32: گیت مطالعه پنج سند و تست‌های fail-closed؛ merge commit `cf3dbca963596453624abd4b29a613cb19cd3d66`.
- PR #37: بودجه مقاوم خلاصه پنج سند؛ merge commit `52fe3e3d9a9742af1d13336f0319454db562a214`؛ CI موفق.
- PR #38: همگام‌سازی وضعیت PR #37؛ merge commit `2c14797254f638601792821f32d17b02e51e5dcf`.
- PR #39: حالت `READ_ONLY_CONTENT`؛ merge commit `ccec4756a2d7fe18dc7edf12679589c7df9cd2f2`؛ CI موفق.
- PR #40: همگام‌سازی STATE و CURRENT_TASK؛ merge commit `dfbea76ba29cfe5b3f33495c2dec765a94d3c167`؛ CI run `49892925389` موفق.
- CI گیت پنج‌سندی کنترل‌سنتر در PR #32 موفق بود؛ این مدرک به‌تنهایی تبعیت تمام entrypointها را ثابت نمی‌کند.

## موارد باز
1. بازبینی PR #41 و تصمیم مالک درباره ادغام؛ CI فعلی موفق است.
2. پس از تأیید و ادغام، read-back کد و پنج سند از main.
3. اجرای آزمون‌های read-only کنترل‌شده برای مسیرهای عملیاتی؛ بدون PAPER یا سفارش واقعی.
4. طراحی مستقل STRICT_READ_ONLY و offset پایدار؛ gateway تا مجوز جداگانه دست‌نخورده بماند.
5. اثبات تبعیت هر عامل/ابزار خارجی به‌صورت جداگانه؛ فایل راهنما به‌تنهایی تضمین نیست.

## اقدام بعدی
PR #41 را بازبینی کن؛ پس از تأیید مالک، merge جداگانه انجام شود. تا آن زمان هیچ dispatch، PAPER یا عملیات بیرونی اجرا نکن.
