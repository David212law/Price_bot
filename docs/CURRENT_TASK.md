# کار جاری Price_bot

## کار جاری
- عنوان: طراحی و آماده‌سازی جداسازی واقعی پروژه‌ها در ایجنت مشترک.
- مبنا: main در شروع کار `4ca0f9276fb26fdd0fa7448a263a69d18a378b69`؛ شاخه کاری `architecture/project-isolation-simplification-20261218`.
- درخواست/مجوز مالک: «بله سریعتر انجامش بده»؛ محدوده فعلی فقط طرح مستنداتی، شاخه و PR است.
- پنج سند مرجع و اسناد اختصاصی Sasan از main مستقیماً خوانده شدند؛ fingerprintها در action ledger با شناسه `ACT-20261218-ARCH-001` ثبت شده‌اند.
- یافته مهم: Sasan در projects.json مقدار `registered_in_monorepo_planning_only` دارد، ولی شرط planning-only در control_center.py مقدار `registered_external_pending_connection` را بررسی می‌کند. read_repo_file ریشه پروژه را enforce نمی‌کند و search_repository سراسری است؛ تست orchestration اختصاصی Sasan نیز پیدا نشد.
- سند هدف معماری: `docs/PROJECT_ISOLATION_ARCHITECTURE.md`. اصل: Gateway و poller مشترک حفظ شوند؛ هسته مشترک با Project Profile و Policy Gate؛ جداسازی اسناد، ریشه فایل، ابزارها، workflowها، گزارش و state.
- PR #94 یک modularization عمومی است و منطق analyze()/Sasan gating را تغییر نداده؛ ادغام آن این نقص را حل نمی‌کند.

## محدوده مجاز فعلی
- فقط مستندات معماری/وضعیت/دفتر در شاخه فوق، CI و PR برای بازبینی.
- هیچ runtime/code، Gateway، config مرکزی، workflow، schedule، secret، Provider setting، PAPER engine/state، Bale dispatch یا عملیات خارجی تغییر نکند.
- پروژه Activepieces دست‌نخورده بماند؛ هیچ انتشار Instagram انجام نشود.
- PR/شاخه به main ادغام نشود؛ طبق PROJECT_CONTROL ادغام نیازمند تصمیم جداگانه مالک است.

## معیارهای عبور
1. طرح و محدوده در GitHub ثبت و read-back شود.
2. CI مستندات/تست‌های موجود روی شاخه اجرا و نتیجه واقعی بررسی شود.
3. مرحله بعد فقط با مجوز مستقل برای Policy Gate و تغییرات runtime آغاز شود.
4. تست‌های مثبت/منفی اجباری: project spoofing، مسیر خارج از ریشه، جست‌وجوی سراسری، dispatch ساسان، پروژه ناشناخته، دسترسی متقاطع فایل/گزارش؛ همه باید fail-closed باشند.

## موارد باز
- Policy Gate هنوز پیاده‌سازی نشده؛ جداسازی runtime هنوز برقرار و اثبات نشده است.
- آزمون read-only E2E برای هر دو مسیر هنوز اجرا نشده است.
- PR #94 جداگانه باز است و تا ارزیابی کامل Sasan نباید معادل رفع جداسازی تلقی شود.

## اقدام بعدی
- PR مستنداتی #95 ایجاد شد و چهار فایل از شاخه read-back شدند؛ PR باز و merge نشده است.
- CI نهایی روی head `42f0f4d5325f570df4d34fe4e0857d0f1a6c29b1`، run `50343853393`، 7 suite/113 tests PASS؛ دو مرحله py_compile نیز PASS.
- مرحله مستنداتی تکمیل شد؛ Policy Gate و جداسازی runtime هنوز پیاده‌سازی نشده‌اند. پیش از هر تغییر در control_center.py/config یا Gateway، مجوز صریح و جداگانه runtime لازم است.
