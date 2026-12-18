# وضعیت جاری پروژه Price_bot

> آخرین به‌روزرسانی: 2026-12-18 (UTC)
> اعتبار: تا 2026-12-21؛ پس از آن پنج سند مرجع دوباره خوانده شوند.
> مرجع نهایی: PROJECT_CONTROL.md و PROJECT_PLAN.md در شاخه هدف.

## مأموریت
پژوهش و PAPER قابل ممیزی، ابزارمحور و کم‌کد برای Aster، Hyperliquid، KuCoin و Wallex؛ هیچ معامله واقعی مجاز نیست.

## وضعیت ضدفراموشی
- گیت مشترک scripts/project_control.py هر پنج سند را کامل می‌خواند؛ بودجه منبع 250,000 کاراکتر، اعتبار STATE، سقف 50 خط و کامل بودن CURRENT_TASK را fail-closed می‌سنجد.
- گیت در control_center.py، health_monitor.py، trade_reporting_agent.py، automated_regime_paper.py و bale_gateway.py اجرا می‌شود؛ Gateway پیش از credential/network و Workflow تشخیصی Groq/Z.ai پیش از provider request گیت می‌شوند.
- PR #77/#79/#80/#83/#84 ادغام شدند؛ CI آن‌ها 102/103/107/109/110 تست را PASS کرد؛ regression تزریق کامل STATE/PLAN/CURRENT_TASK به prompt PASS است.
- PR #87/#88 ادغام شدند؛ cron Watchdog برابر 4/5 * * * * است؛ push bootstrap run 50273393279 موفق شد.
- Bale AI Control Center schedule run 50275238284 در 2026-12-18T10:22:08Z موفق شد؛ Health Monitor، Gateway، daily digest و state save همگی PASS بودند.
- این Bale schedule، اجرای schedule مستقل Watchdog نیست؛ در شواهد بررسی‌شده، event=schedule برای خود Watchdog هنوز مشاهده نشده و OPEN است.
- ممیزی مستندات نشان داد README.md و docs/WORKFLOW_CATALOG.md از موجودی واقعی عقب مانده بودند: هر دو سه Workflow را معرفی می‌کردند، درحالی‌که Health Monitor پنج Workflow را الزام می‌کند. اصلاح هر دو سند و regression test همگام‌سازی در PR #89 انجام شد؛ CI run 50319076706 برای commit شاخه PR با 111 تست در 7 suite موفق شد و تست جدید نیز PASS شد. CI پیگیری پس از همگام‌سازی نهایی نیز موفق شد: run 50319272082، تعداد 111 تست در 7 suite؛ regression test جدید PASS است.
- AGENTS.md موجود است و قرارداد پنج‌سندی را تعریف می‌کند؛ Copilot instructions نیز آن را تکمیل می‌کند. وجود این فایل‌ها تبعیت تمام عامل‌های خارجی را اثبات نمی‌کند.

## موارد باز
1. اجرای schedule مستقل Watchdog و job/log واقعی آن؛ علت عدم مشاهده هنوز قطعی نیست و cron دیگر نباید حدسی تغییر کند.
2. چند probe مستقل و متوالی Z.ai برای اثبات پایداری fallback.
3. fault-injection بازیابی interrupted فقط در محیط ایزوله؛ state تولیدی دستکاری نشود.
4. اثبات بارگذاری پنج سند در هر عامل خارجی؛ تا زمان آزمون همان عامل، compliance آن OPEN است.
5. CI پیگیری پس از همگام‌سازی نهایی و review PR #89؛ read-back از main پس از هر merge.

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
