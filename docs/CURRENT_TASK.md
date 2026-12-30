# کار جاری Price_bot

## کار جاری
تکمیل PR مستقل برای گسترش کنترل‌شده محدوده Pullfrog و اصلاح عبور prompt دستیِ مالک، با حفظ گیت پنج‌سندی و محدودیت‌های امنیتی.

## وضعیت
- مبنای main: PR #153 با merge commit 461ed4a65af011823e95311cfda2fd26b650af6c.
- مالک محدوده Pullfrog را به PR review، Issue labeling و CI fixing گسترش داده است؛ اجرای task فقط از workflow_dispatch و با تأیید مالک.
- workflow فعلی prompt ثابت read-only را به سه provider می‌دهد؛ مسیر task دستی هنوز اصلاح نشده است.
- هیچ trigger جدید، permission، secret، Ruleset یا branch protection در این PR تغییر نمی‌کند.
- shell disabled؛ push restricted؛ بدون approve/merge؛ PAPER ONLY.

## اقدام بعدی
اصلاح workflow و context builder برای عبور task دستی پس از تأیید مالک؛ سپس read-back پنج سند، اجرای validator/CI و بررسی شواهد PR. هیچ provider run یا merge تا تأیید جداگانه انجام نشود.

## معیار تکمیل
1. پنج سند کامل، هم‌خوان و در بودجه؛ fingerprints از main واحد.
2. validator واقعی scripts/project_control.py روی پنج سند PASS.
3. context builder task دستی را با policy و fingerprintهای پنج سند ترکیب کند و در ورودی نامعتبر fail-closed شود.
4. هر سه provider prompt یکسان و کنترل‌شده دریافت کنند؛ push restricted و shell disabled باقی بمانند.
5. PR بدون تعارض و تمام checks سبز؛ ادغام به main فقط با تأیید صریح جداگانه مالک.
