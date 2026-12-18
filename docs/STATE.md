# وضعیت جاری پروژه Price_bot

> آخرین به‌روزرسانی: 2026-12-18 (UTC)
> اعتبار: تا 2026-12-21؛ پس از آن پنج سند مرجع دوباره خوانده شوند.
> مرجع نهایی: PROJECT_CONTROL.md و PROJECT_PLAN.md در شاخه هدف.

## مأموریت
پژوهش و PAPER قابل ممیزی، ابزارمحور و کم‌کد برای Aster، Hyperliquid، KuCoin و Wallex؛ هیچ معامله واقعی مجاز نیست.

## وضعیت ضدفراموشی
- گیت مشترک scripts/project_control.py هر پنج سند را کامل می‌خواند؛ بودجه منبع 250,000 کاراکتر، اعتبار STATE، سقف 50 خط و کامل بودن CURRENT_TASK را fail-closed می‌سنجد.
- گیت در control_center.py، health_monitor.py، trade_reporting_agent.py، automated_regime_paper.py و bale_gateway.py اجرا می‌شود؛ Gateway پیش از credential/network و Workflow تشخیصی Groq/Z.ai پیش از provider request گیت می‌شوند.
- PR #77/#79/#80 ادغام شدند؛ CI آن‌ها 102/103/107 تست را PASS کرد. E2E Bale-05 موفق بود: update_id=65، message_id=2071، status=completed، offset=66.
- PR #83 با merge f8ccae3f1090faed4842dca166dd29f18ba5b9fc ادغام شد. CI run 50268405463، job 155044221558 موفق بود؛ 109 تست در 7 suite PASS شدند. آزمون جدید ثابت کرد STATE/PLAN/CURRENT_TASK کامل و بدون EXCERPT BOUNDED به prompt مدل می‌رسند.
- اندازه نهایی اسناد جاری: STATE=2,634 کاراکتر/38 خط؛ PLAN=4,403؛ CURRENT_TASK زیر 5,500. هر سه زیر سقف تزریق مدل (4,000/4,500/5,500) هستند.
- Watchdog Bale در commit fdd16c96c8a5f6fb2ad76708cd7bf7b07c9aaa9e در main و active است؛ تست ایستای آن در CI PR #83 موفق شد، اما اجرای زمان‌بندی واقعی Watchdog هنوز مشاهده نشده است.

## موارد باز
1. آخرین Bale schedule مشاهده‌شده run 50221023235 در 03:57:34Z است؛ باید اجرای schedule جدید و عملکرد Watchdog با run/job/log واقعی اثبات شود. dispatch دستی 50260111721 و downstream 50232334935 جای schedule را نمی‌گیرند.
2. Z.ai پس از خطاهای 429 و network error یک probe زنده موفق داشته؛ پایداری چندباره هنوز اثبات نشده است.
3. fault-injection زنده روی state تولیدی Bale انجام نشده؛ state تولیدی نباید دستکاری شود. بازیابی interrupted، timeout، عدم اجرای دوباره و شکست تحویل در تست ایزوله CI پوشش دارد.
4. AGENTS.md و Copilot فقط عامل‌های سازگار را پوشش می‌دهند؛ بارگذاری پنج سند در هر عامل خارجی باید جداگانه اثبات شود.

## قواعد حیاتی
- هیچ معامله واقعی مجاز نیست؛ فقط PAPER. PAPER ONLY.
- فقط سبد رژیم جاری فعال باشد؛ هیچ سفارش واقعی، برداشت، انتقال وجه، تغییر حساب یا دسترسی به Secret.
- پیش از هر اقدام، پنج سند main و مجوز همان اقدام بررسی شود؛ اقدام مهم پیش/پس در action_ledger ثبت شود.
- حافظه مکالمه و خلاصه مدل منبع حقیقت نیستند؛ در هر جلسه کاری اسناد شاخه هدف دوباره خوانده شوند.
- CI، فایل فعال یا dispatch پذیرفته‌شده به‌تنهایی اثبات اجرای زنده نیست.

## فایل‌های اجباری برای مطالعه
1. docs/STATE.md
2. docs/PLAN.md
3. docs/CURRENT_TASK.md
4. PROJECT_CONTROL.md
5. PROJECT_PLAN.md
