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
- PR #83 با merge f8ccae3f1090faed4842dca166dd29f18ba5b9fc ادغام شد؛ CI run 50268405463 با 109 تست/7 suite PASS. regression test ثابت کرد STATE/PLAN/CURRENT_TASK کامل و بدون EXCERPT BOUNDED به prompt مدل می‌رسند.
- PR #84 با merge 64c877d1396f0ea9423f0c8f0113e7bdd00b1d7e ادغام شد؛ CI run 50269256641 با 110 تست/7 suite PASS. تغییر اسناد مرجع و AGENTS/Copilot اکنون CI را trigger می‌کند.
- Watchdog bootstrap run 50269397109 (event=push) موفق شد؛ log: PROJECT_DOCUMENTS_READ=5، stale age_seconds=3463 و dispatch همان Bale poller موجود. Bale run 50269417506 نیز success شد؛ Health Monitor و Process authorized Bale commands موفق بودند.
- پس از Bale run فوق، .bale_state.json همچنان offset=66 و آخرین update_id=65/message_id=2071 را نشان می‌دهد؛ update جدیدی پردازش نشده است. این با موفقیت poller سازگار است و به‌تنهایی اثبات دریافت پیام جدید نیست.
- اندازه اسناد جاری: STATE=2,664 کاراکتر/37 خط؛ PLAN=4,490؛ CURRENT_TASK=2,188؛ هر سه زیر سقف تزریق 4,000/4,500/5,500 هستند.

## موارد باز
1. اجرای schedule واقعی Watchdog/Bale هنوز مشاهده نشده؛ bootstrap ناشی از push موفق بود، اما schedule مستقل باید با run/job/log اثبات شود.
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
