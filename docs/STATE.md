# وضعیت جاری پروژه Price_bot

> آخرین به‌روزرسانی: 2026-12-18 (UTC)
> اعتبار: تا 2026-12-21؛ پس از آن پنج سند مرجع دوباره خوانده و اعتبار این خلاصه بازبینی شود.
> مرجع نهایی: PROJECT_CONTROL.md و PROJECT_PLAN.md؛ پنج سند مرجع در شاخه هدف. این فایل خلاصه وضعیت است، نه جایگزین اسناد اصلی.

## مأموریت
پژوهش و PAPER قابل ممیزی، ابزارمحور و کم‌کد برای Aster، Hyperliquid، KuCoin و Wallex؛ معامله واقعی، برداشت و تغییر مجوز حساب ممنوع است.

## ضدفراموشی — وضعیت اثبات‌شده
- گیت مشترک `scripts/project_control.py` هر پنج سند را کامل می‌خواند و در ورودی‌های عملیاتی/تشخیصی fail-closed اعتبار، بودجه، انقضا و کامل بودن CURRENT_TASK را بررسی می‌کند.
- گیت در Control Center، Health Monitor، reporting agent، automated PAPER و Bale Gateway اجرا می‌شود؛ Gateway پیش از credential/network گیت می‌شود.
- Gateway journal، ثبت in_progress، offset پس از تعیین تکلیف، atomic state و recovery at-most-once دارد؛ آزمون‌های ایزوله fault/recovery در CI PASS شده‌اند.
- PRهای #83/#84 و #89 تا #91 شواهد تزریق کامل context، inventory و تست‌های regression را ثبت کرده‌اند؛ CIهای گزارش‌شده 113 تست/7 suite را PASS کرده‌اند.
- Bale E2E-05 و E2E-04 هر دو مسیر deterministic_read_only_audit را اجرا کردند؛ هیچ‌کدام مسیر عادی LLM/tool-call را اثبات نمی‌کنند.
- E2E-04: run `50327046479` از نوع workflow_dispatch و موفق؛ Health Monitor PASS؛ Gateway آخرین پیام را با update_id=66/message_id=2076/status=completed/offset=67 ثبت کرد. گزارش اصلاح‌شده در مسیر دقیق `reports/control_center/BALE-E2E-20261218-04.md` با PR #93 و merge commit `284748541ee5fc3a8a06483437af9dffe59b35e4` در main قرار گرفت.
- گزارش اولیه E2E-04 به‌اشتباه نبود dispatch را ادعا کرد؛ Actions API workflow_dispatch را نشان می‌دهد. همچنین گزارش در مسیر زمان‌دار ذخیره شده بود، نه مسیر درخواستی.
- آخرین schedule event پس از 15:00Z فقط PAPER run `50321669487` در 15:01:33Z است؛ Bale schedule آخرین بار run `50275238284` در 10:22:08Z بوده. cadence پایدار و Watchdog schedule اثبات نشده‌اند.
- عدم فراموشی مطلق یا تبعیت تمام عامل‌های خارجی تضمین‌شده نیست؛ فقط مسیرهای آزموده‌شده compliant محسوب می‌شوند.

## جداسازی پروژه‌ها — وضعیت
- ممیزی main یک mismatch واقعی یافت: وضعیت Sasan در registry برابر `registered_in_monorepo_planning_only` است، اما شرط planning-only در `control_center.py` مقدار دیگری را بررسی می‌کند؛ همچنین ابزارهای خواندن/جست‌وجو هنوز project-root isolation ندارند.
- طرح حداقلی در `docs/PROJECT_ISOLATION_ARCHITECTURE.md` روی شاخه مستنداتی ثبت شده؛ این فقط طرح است و runtime هنوز اصلاح یا ایزوله نشده است.
- Sasan باید planning-only بماند؛ هیچ workflow/dispatch/PAPER یا دسترسی به فایل‌های Price_bot برای آن مجاز نیست تا Policy Gate و آزمون‌های منفی مستقل پیاده شوند.
- PR #94 به‌تنهایی جداسازی Sasan را اثبات نمی‌کند؛ بازبینی/ادغام آن از این کار جداست.

## موارد باز
1. اجرای مستقل مسیر عادی LLM/tool-call در Bale و ثبت نام Provider/model واقعی، مرحله فراخوانی و خطا/پاسخ؛ E2E-04/05 فقط deterministic هستند.
2. چند اجرای مستقل Z.ai/Nabeghe برای اثبات پایداری Provider و fallback؛ یک probe کافی نیست.
3. چند اجرای مستقل schedule برای Bale، Watchdog و PAPER؛ cadence کامل هنوز اثبات نشده است.
4. اثبات بارگذاری پنج سند در هر عامل خارجی از طریق همان عامل؛ تا آن زمان compliance آن OPEN است.
5. پیاده‌سازی و آزمون Policy Gate و جداسازی واقعی Price_bot/Sasan؛ در این مرحله فقط طرح مستنداتی انجام شده است.

## قواعد حیاتی
- هیچ معامله واقعی مجاز نیست؛ فقط سبد رژیم جاری فعال باشد. PAPER ONLY؛ هیچ سفارش واقعی، برداشت، انتقال وجه یا تغییر حساب مجاز نیست.
- Secret/credential خوانده یا چاپ نشود.
- پیش از هر اقدام، پنج سند شاخه هدف و مجوز همان اقدام بررسی شود؛ اقدامات مهم پیش/پس در action_ledger ثبت شوند.
- CI، فعال بودن Workflow، workflow_dispatch یا یک schedule موفق به‌تنهایی اثبات cadence یا موفقیت مسیر مدل نیست.
- حافظه مکالمه و خلاصه مدل مرجع وضعیت نیستند؛ هر جلسه کاری با خواندن اسناد شاخه هدف آغاز شود.
- هدف کاهش وابستگی به حافظه و fail-closed است؛ عدم فراموشی مطلق برای هیچ مدل یا عامل خارجی تضمین‌شدنی نیست.

## فایل‌های اجباری برای مطالعه
1. PROJECT_CONTROL.md
2. PROJECT_PLAN.md
3. docs/STATE.md
4. docs/PLAN.md
5. docs/CURRENT_TASK.md
