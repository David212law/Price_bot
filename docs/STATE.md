# وضعیت جاری پروژه Price_bot

> آخرین به‌روزرسانی: 2026-12-18 (UTC)
> اعتبار: تا 2026-12-21؛ پس از آن پنج سند مرجع دوباره خوانده شوند.
> مرجع نهایی: PROJECT_CONTROL.md و PROJECT_PLAN.md در شاخه هدف.

## مأموریت
پژوهش و PAPER قابل ممیزی، ابزارمحور و کم‌کد برای Aster، Hyperliquid، KuCoin و Wallex؛ هیچ معامله واقعی مجاز نیست.

## وضعیت ضدفراموشی
- گیت مشترک `scripts/project_control.py` هر پنج سند را کامل می‌خواند؛ سقف منبع 250,000 کاراکتر، اعتبار STATE، سقف 50 خط و کامل/یکتای CURRENT_TASK را fail-closed بررسی می‌کند.
- گیت در control_center، health_monitor، trade_reporting_agent، automated_regime_paper و bale_gateway اجرا می‌شود؛ Gateway پیش از credential/network و Workflow تشخیصی Groq/Z.ai پیش از provider request گیت می‌شوند.
- PRهای #77/#79/#80/#83/#84 ادغام شدند؛ CI تا 110 تست PASS و تزریق کامل STATE/PLAN/CURRENT_TASK به prompt آزموده شد.
- PRهای #87/#88 ادغام شدند؛ cron Watchdog برابر `4/5 * * * *` است؛ push bootstrap موفق بود.
- PRهای #89/#90/#91 ادغام شدند؛ inventory پنج Workflow و regression guardها همگام شدند. PR #91 با merge commit `cc5d2d247e126ad08cc9405f1c39fc8f65faf0d7`؛ CI run `50322540663` با 113 تست/7 suite PASS.
- تست‌های ایزوله Gateway برای state خراب، atomic write، شکست ACK، interrupted-not-replayed، شکست تحویل/retry و timeout در CI PASS هستند؛ همگی با state موقت/mock اجرا شده‌اند، نه state تولیدی.
- Bale E2E-05 مسیر deterministic read-only audit را با پنج سند، hash/اندازه، Health Monitor، report و ledger تأیید کرد؛ این مدرک مسیر عادی LLM/tool-call یا پایداری provider را اثبات نمی‌کند.
- schedule run `50321669487` برای automated_regime_paper در 15:01:33Z موفق شد؛ preflight، research و artifact upload PASS. Bale downstream run `50322031799` نیز report/state save را با موفقیت انجام داد؛ daily digest طبق شرط روزانه skipped بود.
- پس از 15:00Z فقط همان یک event=schedule دیده شد؛ schedule مستقل bale_chat و bale_schedule_watchdog و تکرار schedule PAPER اثبات نشده‌اند. این بازیابی جزئی است، نه cadence پایدار.
- سه workflow زمان‌بندی‌شده در metadata فعال‌اند: bale_chat (444659098)، bale_schedule_watchdog (459028961)، automated_regime_paper (447361956). علت اختلال schedule قطعی نیست؛ cron حدسی بیشتری تغییر نمی‌کند.
- AGENTS.md و Copilot instructions قرارداد پنج‌سندی را تعریف می‌کنند؛ تبعیت تمام عامل‌های خارجی با وجود این فایل‌ها ثابت نمی‌شود.

## موارد باز
1. چند اجرای مستقل schedule برای Bale، Watchdog و PAPER؛ فقط یک event جدید پس از توقف قبلی ثبت شده است.
2. چند probe مستقل و متوالی Z.ai؛ فقط read-only و بدون اجرای tool/dispatch.
3. اثبات مسیر عادی LLM/tool-call در عامل Bale و بارگذاری پنج سند در همان مسیر؛ E2E-05 فقط deterministic audit را پوشش می‌دهد.

## قواعد حیاتی
- PAPER ONLY؛ هیچ معامله واقعی، برداشت، انتقال وجه یا تغییر حساب مجاز نیست.
- فقط سبد رژیم جاری فعال باشد؛ هیچ Secret/credential خوانده یا چاپ نشود.
- پیش از هر اقدام، پنج سند شاخه هدف و مجوز همان اقدام بررسی شود؛ اقدامات مهم پیش/پس در action_ledger ثبت شوند.
- CI، فعال بودن Workflow، push bootstrap یا dispatch پذیرفته‌شده به‌تنهایی اثبات schedule زنده نیست.
- حافظه مکالمه و خلاصه مدل مرجع وضعیت نیستند؛ هر جلسه کاری با خواندن اسناد شاخه هدف آغاز شود.
- هدف کاهش وابستگی به حافظه و fail-closed است؛ عدم فراموشی مطلق برای هیچ مدل یا عامل خارجی تضمین‌شدنی نیست.

## فایل‌های اجباری برای مطالعه
1. docs/STATE.md
2. docs/PLAN.md
3. docs/CURRENT_TASK.md
4. PROJECT_CONTROL.md
5. PROJECT_PLAN.md
