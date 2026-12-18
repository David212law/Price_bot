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
- PR #89 ادغام شد: README و WORKFLOW_CATALOG با پنج Workflow فعال همگام شدند؛ regression guardها وجود هر پنج مسیر در اسناد، نبود ادعای غیرفعال‌بودن Watchdog و تطبیق inventory واقعی checkout با EXPECTED_WORKFLOWS را کنترل می‌کنند؛ CI 113 تست/7 suite PASS.
- PR #90 ادغام شد: وضعیت STATE/CURRENT_TASK پس از PR #89 اصلاح شد؛ CI post-merge run 50321808925 با 113 تست/7 suite موفق.
- PR #91 نیز ادغام شد: merge commit `cc5d2d247e126ad08cc9405f1c39fc8f65faf0d7`؛ CI run `50322540663` completed/success با 113 تست/7 suite. اسناد وضعیت باید نتیجه ادغام #91 را نیز ثبت کنند.
- پوشش ایزوله خطا/بازیابی Gateway در CI شامل state خراب، atomic write، شکست ACK، interrupted-not-replayed، شکست تحویل نهایی/ retry و timeout است؛ تست‌ها با TemporaryDirectory و mock انجام شده‌اند. این پوشش واحدی PASS است؛ fault-injection روی state تولیدی انجام نشده و نباید انجام شود.
- Bale E2E-05 مسیر deterministic read-only audit را با پنج سند، fingerprint/اندازه، Health Monitor، گزارش و ledger تأیید کرد؛ این مدرک، مسیر عادی LLM/tool-call و پایداری provider را اثبات نمی‌کند.
- schedule run جدید 50321669487 برای automated_regime_paper.yml در 15:01:33Z ثبت و completed/success شد؛ read-only preflight، research و artifact upload همگی success.
- پس از آن Bale workflow_run=50322031799 در 15:03:24Z completed/success شد؛ Health Monitor، PAPER artifact download، processing، PAPER report و state save موفق؛ daily digest به‌دلیل شرط روزانه skipped شد.
- بعد از 15:00Z تا زمان آخرین query فقط یک event=schedule (همان automated_regime_paper) ثبت شده؛ schedule مستقل bale_chat و bale_schedule_watchdog هنوز اثبات نشده‌اند. این یک نشانه بازیابی جزئی است، نه اثبات سلامت همه scheduleها.
- سه workflow زمان‌بندی‌شده در metadata GitHub همچنان active هستند: bale_chat.yml (ID 444659098)، bale_schedule_watchdog.yml (ID 459028961)، automated_regime_paper.yml (ID 447361956). علت تأخیر/توقف کامل scheduleها قطعی نیست؛ تنظیمات Actions از connector قابل‌خواندن نبود؛ cron حدسی بیشتری تغییر نمی‌کند.
- پنج سند مرجع، README/catalog/test و ledger پس از PR #89 و پنج سند مرجع پس از PR #90 از main read-back شدند.
- AGENTS.md موجود است و قرارداد پنج‌سندی را تعریف می‌کند؛ Copilot instructions نیز آن را تکمیل می‌کند. وجود این فایل‌ها تبعیت تمام عامل‌های خارجی را اثبات نمی‌کند.

## موارد باز
1. اجرای schedule مستقل bale_chat.yml و bale_schedule_watchdog.yml و تکرار موفق schedule automated_regime_paper؛ فقط یک schedule event جدید پس از توقف قبلی دیده شده است.
2. چند probe مستقل و متوالی Z.ai برای اثبات پایداری fallback؛ فقط اجرای read-only و بدون اجرای tool/dispatch.
3. اثبات مسیر عادی LLM/tool-call در عامل Bale و بارگذاری پنج سند در همان مسیر؛ E2E-05 فقط مسیر deterministic audit را اثبات کرده است.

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
