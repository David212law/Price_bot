# وضعیت جاری پروژه Price_bot

> آخرین به‌روزرسانی: 2026-12-18 (UTC)
> اعتبار: تا 2026-12-21؛ پس از آن پنج سند مرجع دوباره خوانده شوند.
> مرجع نهایی: PROJECT_CONTROL.md و PROJECT_PLAN.md در شاخه هدف.

## مأموریت
پژوهش و PAPER قابل ممیزی، ابزارمحور و کم‌کد برای Aster، Hyperliquid، KuCoin و Wallex؛ هیچ معامله واقعی مجاز نیست.

## وضعیت ضدفراموشی
- گیت مشترک scripts/project_control.py هر پنج سند را کامل می‌خواند؛ بودجه منبع 250,000 کاراکتر، اعتبار STATE، سقف 50 خط و کامل بودن CURRENT_TASK را fail-closed می‌سنجد.
- گیت در control_center.py، health_monitor.py، trade_reporting_agent.py، automated_regime_paper.py و bale_gateway.py اجرا می‌شود؛ Gateway پیش از credential/network و Workflow تشخیصی Groq/Z.ai پیش از provider request گیت می‌شوند.
- PR #77، #79 و #80 در main ادغام شدند؛ CI به‌ترتیب 102، 103 و 107 تست را با موفقیت گذراند. E2E عادی Bale با شناسه BALE-E2E-20261218-05 موفق بود: update_id=65، message_id=2071، status=completed، offset=66.
- Watchdog زمان‌بندی Bale در commit fdd16c96c8a5f6fb2ad76708cd7bf7b07c9aaa9e به main افزوده و در GitHub active است؛ اما برای این commit هیچ check-run و در 50 اجرای اخیر Actions هیچ اجرای Watchdog مشاهده نشد. عملکرد زمان‌بندی آن هنوز اثبات نشده است.
- آخرین Bale schedule مشاهده‌شده run 50221023235 در 03:57:34Z است؛ dispatch دستی 50260111721 و downstream run 50232334935 موفق بوده‌اند، اما جای schedule را نمی‌گیرند.

## موارد باز
1. اجرای schedule بعدی و عملکرد واقعی Watchdog باید با run/job/log مستقل اثبات شود.
2. Z.ai پس از خطاهای 429 و network error یک probe زنده موفق داشته؛ پایداری چندباره هنوز اثبات نشده است.
3. fault-injection زنده روی state تولیدی Bale انجام نشده؛ state تولیدی نباید دستکاری شود. بازیابی interrupted، timeout، عدم اجرای دوباره و شکست تحویل در تست ایزوله CI پوشش دارد.
4. AGENTS.md و Copilot فقط عامل‌های سازگار را پوشش می‌دهند؛ بارگذاری پنج سند در هر عامل خارجی باید جداگانه اثبات شود.
5. prompt مدل اکنون فقط گزیده‌ای از STATE و PLAN بزرگ را می‌فرستد؛ باید اسناد جاری زیر سقف تزریق قرار گیرند تا کامل به مدل برسند.

## قواعد حیاتی
- هیچ معامله واقعی مجاز نیست؛ فقط PAPER. PAPER ONLY.
- فقط سبد رژیم جاری فعال باشد؛ هیچ سفارش واقعی، برداشت، انتقال وجه، تغییر حساب یا دسترسی به Secret.
- پیش از هر اقدام، پنج سند main و مجوز همان اقدام بررسی شود؛ اقدام مهم پیش/پس در action_ledger ثبت شود.
- حافظه مکالمه و خلاصه مدل منبع حقیقت نیستند؛ در هر جلسه کاری اسناد شاخه هدف دوباره خوانده شوند.
- فقط سبد رژیم جاری فعال باشد؛ در نبود سبد واجد شرایط، عدم معامله.
- CI، فایل فعال یا dispatch پذیرفته‌شده به‌تنهایی اثبات اجرای زنده نیست.

## فایل‌های اجباری برای مطالعه
1. docs/STATE.md
2. docs/PLAN.md
3. docs/CURRENT_TASK.md
4. PROJECT_CONTROL.md
5. PROJECT_PLAN.md
