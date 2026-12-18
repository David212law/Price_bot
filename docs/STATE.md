# وضعیت جاری پروژه Price_bot

> آخرین به‌روزرسانی: 2026-12-18 (UTC)
> اعتبار: تا 2026-12-21؛ پس از آن پنج سند مرجع دوباره خوانده شوند.
> مرجع نهایی: PROJECT_CONTROL.md و PROJECT_PLAN.md در شاخه هدف.

## مأموریت
پژوهش و PAPER قابل ممیزی، ابزارمحور و کم‌کد برای Aster، Hyperliquid، KuCoin و Wallex؛ هیچ معامله واقعی مجاز نیست.

## وضعیت ضدفراموشی
- گیت مشترک scripts/project_control.py هر پنج سند را کامل می‌خواند؛ بودجه منبع 250,000 کاراکتر، اعتبار STATE، سقف 50 خط و کامل بودن CURRENT_TASK را fail-closed می‌سنجد.
- گیت در control_center.py، health_monitor.py، trade_reporting_agent.py، automated_regime_paper.py و bale_gateway.py اجرا می‌شود؛ Gateway پیش از credential/network و Workflow تشخیصی Groq/Z.ai پیش از provider request گیت می‌شوند.
- PR #77/#79/#80 ادغام شدند؛ CI آن‌ها 102/103/107 تست را PASS کرد. E2E عادی Bale-05 موفق بود: update_id=65، message_id=2071، status=completed، offset=66.
- PR #83 ادغام شد؛ CI run 50268405463 با 109 تست/7 suite PASS؛ تزریق کامل STATE/PLAN/CURRENT_TASK به prompt در regression test اثبات شد.
- PR #84 ادغام شد؛ CI run 50269256641 با 110 تست/7 suite PASS؛ تغییر اسناد مرجع و AGENTS/Copilot اکنون CI را trigger می‌کند.
- Watchdog bootstrap run 50269397109 (event=push) موفق؛ پنج سند PASS، poller stale و همان bale_chat.yml موجود dispatch شد. Bale run 50269417506 نیز success شد.
- PR #87 و #88 ادغام شدند؛ PR #88 cron Watchdog را به syntax مستند start/step یعنی 4/5 * * * * تغییر داد؛ push bootstrap run 50273393279 success شد.
- Bale AI Control Center یک schedule مستقل موفق دارد: run 50275238284 در 2026-12-18T10:22:08Z؛ job control، Health Monitor، Gateway، daily digest و ذخیره state همگی success شدند.
- مهم: run 50275238284 متعلق به Bale AI Control Center است، نه Watchdog. در فهرست event=schedule بررسی‌شده، هیچ run با نام Bale Poller Schedule Watchdog مشاهده نشد؛ بنابراین schedule مستقل Watchdog هنوز OPEN است.
- PR #83/#84 و تست‌های CI اثبات می‌کنند مسیرهای کد مشخص، اسناد کامل را به مدل تزریق می‌کنند؛ این به‌تنهایی تبعیت تمام عامل‌های بیرونی را ثابت نمی‌کند.

## موارد باز
1. اجرای schedule مستقل Watchdog: Workflow active و push bootstrap موفق است، اما event=schedule برای خود Watchdog هنوز مشاهده نشده؛ علت actor/platform قطعی نیست.
2. Z.ai: پس از خطاهای 429 و network error یک probe زنده read-only موفق بوده؛ پایداری چندباره هنوز اثبات نشده است.
3. fault-injection زنده روی state تولیدی Bale انجام نشده؛ state تولیدی نباید دستکاری شود. بازیابی interrupted، timeout، عدم اجرای دوباره و شکست تحویل در تست ایزوله CI پوشش دارد.
4. AGENTS.md و Copilot فقط عامل‌های سازگار را پوشش می‌دهند؛ بارگذاری پنج سند در هر عامل خارجی باید جداگانه اثبات شود. حافظه مکالمه و خلاصه مدل منبع حقیقت نیستند.

## قواعد حیاتی
- هیچ معامله واقعی مجاز نیست؛ فقط PAPER. PAPER ONLY.
- فقط سبد رژیم جاری فعال باشد؛ هیچ سفارش واقعی، برداشت، انتقال وجه، تغییر حساب یا دسترسی به Secret.
- پیش از هر اقدام، پنج سند main و مجوز همان اقدام بررسی شود؛ اقدام مهم پیش/پس در action_ledger ثبت شود.
- CI، فایل فعال، push bootstrap یا dispatch پذیرفته‌شده به‌تنهایی اثبات schedule زنده نیست.
- حافظه مکالمه و خلاصه مدل مرجع وضعیت نیستند؛ در هر جلسه کاری اسناد شاخه هدف دوباره خوانده شوند.

## فایل‌های اجباری برای مطالعه
1. docs/STATE.md
2. docs/PLAN.md
3. docs/CURRENT_TASK.md
4. PROJECT_CONTROL.md
5. PROJECT_PLAN.md
