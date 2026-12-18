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
- ممیزی Actions API: query با event=schedule و created > 2026-12-18T10:22:50Z برابر total_count=0 بود؛ بعد از آخرین Bale schedule هیچ event زمان‌بندی‌شده‌ای برای هیچ workflow مشاهده نشد.
- سه workflow زمان‌بندی‌شده در metadata GitHub همچنان active هستند: bale_chat.yml (ID 444659098)، bale_schedule_watchdog.yml (ID 459028961)، automated_regime_paper.yml (ID 447361956). آخرین schedule run مشاهده‌شده فقط Bale AI Control Center است؛ schedule مستقل Watchdog اثبات نشده است.
- علت توقف scheduleها مشخص نیست؛ مشکل به Watchdog محدود نیست و می‌تواند در trigger/scheduler/actor سطح مخزن باشد. endpoint تنظیمات Actions مخزن از connector در دسترس نبود؛ cron حدسی بیشتری تغییر نمی‌کند.
- PR #89 با merge commit e49ff38351c233de2810ed08da0d6abf21d47335 ادغام شد. README و WORKFLOW_CATALOG با پنج Workflow فعال همگام‌اند؛ regression testها وجود هر پنج مسیر در اسناد، نبود ادعای غیرفعال‌بودن Watchdog و تطبیق inventory واقعی checkout با EXPECTED_WORKFLOWS را کنترل می‌کنند.
- CI نهایی PR #89: run 50321202235 completed/success؛ 113 تست در 7 suite؛ هر دو تست جدید PASS و بدون failure/traceback. پس از ادغام، پنج سند مرجع و README/catalog/test/ledger از main read-back شدند.
- AGENTS.md موجود است و قرارداد پنج‌سندی را تعریف می‌کند؛ Copilot instructions نیز آن را تکمیل می‌کند. وجود این فایل‌ها تبعیت تمام عامل‌های خارجی را اثبات نمی‌کند.

## موارد باز
1. بازگشت event=schedule برای سه workflow فعال؛ آخرین schedule run مشاهده‌شده 50275238284 در 10:22:08Z و بعد از 10:22:50Z هیچ run ثبت نشده. علت actor/platform قطعی نیست و تنظیمات Actions از connector قابل‌خواندن نبود.
2. چند probe مستقل و متوالی Z.ai برای اثبات پایداری fallback؛ فقط اجرای read-only و بدون اجرای tool/dispatch.
3. fault-injection بازیابی interrupted فقط در محیط ایزوله؛ state تولیدی دستکاری نشود.
4. اثبات بارگذاری پنج سند در هر عامل خارجی؛ تا زمان آزمون همان عامل، compliance آن OPEN است.

## قواعد حیاتی
- هیچ معامله واقعی مجاز نیست؛ فقط PAPER. PAPER ONLY.
- فقط سبد رژیم جاری فعال باشد؛ هیچ سفارش واقعی، برداشت، انتقال وجه، تغییر حساب یا دسترسی به Secret.
- پیش از هر اقدام، پنج سند شاخه هدف و مجوز همان اقدام بررسی شود؛ اقدام مهم پیش/پس در action_ledger ثبت شود.
- CI، فایل فعال، push bootstrap یا dispatch پذیرفته‌شده به‌تنهایی اثبات schedule زنده نیست.
- حافظه مکالمه و خلاصه مدل مرجع وضعیت نیستند؛ در هر جلسه کاری اسناد شاخه هدف دوباره خوانده شوند.
- هدف، fail-closed و کاهش وابستگی به حافظه مکالمه است؛ عدم فراموشی مطلق برای هیچ مدل یا عامل خارجی تضمین‌شدنی نیست.

## فایل‌های اجباری برای مطالعه
1. docs/STATE.md
2. docs/PLAN.md
3. docs/CURRENT_TASK.md
4. PROJECT_CONTROL.md
5. PROJECT_PLAN.md
