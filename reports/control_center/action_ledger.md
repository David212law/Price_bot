

### ACT-20261218-ARCH-001 — آغاز ساده‌سازی معماری و مرزبندی پروژه‌ها
- زمان UTC: 2026-12-18
- درخواست/مجوز: پاسخ صریح مالک «بله سریعتر انجامش بده» به پیشنهاد ساده‌سازی ساختار ایجنت و جداسازی Price_bot و Sasan Mehregan Media؛ مجوز فعلی محدود به طراحی/مستندسازی و شاخه/PR است.
- هدف: تعریف معماری حداقلی مشترک با جداسازی واقعی context، فایل‌ها، ابزارها، workflowها و گزارش‌های هر پروژه؛ رفع ریسک planning-only ساسان.
- علت: در main، وضعیت واقعی Sasan برابر `registered_in_monorepo_planning_only` است اما شرط کد `registered_external_pending_connection` را می‌سنجد؛ ابزارهای انتخابی نیز به مسیرهای عمومی ریپو و workflowهای مشترک دسترسی بالقوه دارند. آزمون اختصاصی Sasan در تست orchestration پیدا نشد.
- محدوده مجاز این مرحله: شاخه `architecture/project-isolation-simplification-20261218`، سند معماری جدید و همگام‌سازی اسناد وضعیت/برنامه و همین دفتر؛ ساخت PR برای بازبینی.
- خارج از محدوده: تغییر runtime/code، `scripts/bale_gateway.py`، `scripts/control_center.py`، `control_center/config/*`، workflowها، schedule، secrets، Provider settings، PAPER engine/state، پیام/اجرای زنده Bale، dispatch، معامله و merge.
- مبنای main هنگام شروع: `4ca0f9276fb26fdd0fa7448a263a69d18a378b69`.
- پنج سند مرجع خوانده‌شده از main:
  - `PROJECT_CONTROL.md`: `0f9f9d8fc6497ffd9e5cc9a761c4a440e89ceead`
  - `PROJECT_PLAN.md`: `0040c81e7a76cd1f41e2256ca7704bf9481958c4`
  - `docs/STATE.md`: `10f7061cf8acb3b57abf7882440a37bd582cb9cb`
  - `docs/PLAN.md`: `c2e68532bb4a7810c5a0df33b9357674c806c3b4`
  - `docs/CURRENT_TASK.md`: `f230f1749170c615b218c8cdf6b9b0c0d0491771`
- اسناد ساسان و تنظیمات بررسی‌شده:
  - `projects/sasan_mehregan_media/README.md`: `679d588557109d3a40891abb9a383d9ed1a1f61b`
  - `projects/sasan_mehregan_media/PROJECT_CONTROL.md`: `06a909b5da47e57c76794c8796145d70902ddf08`
  - `projects/sasan_mehregan_media/TOOLING_PLAN.md`: `619e1bacd6845f1cbe77d781d6bd219aa20877d0`
  - `control_center/SASAN_MEDIA_CONTROL.md`: `95774683b88175c20d1f7982b4617578ae883d1d`
  - `control_center/config/projects.json`: `a311a33a21e0b879f09a02a7d396256d794862a9`
- وضعیت پیش از اقدام: PR #94 باز و صرفاً modularization عمومی؛ منطق `analyze()` و گیت Sasan در آن تغییر نکرده و آزمون اختصاصی Sasan ندارد. PR #94 ادغام نمی‌شود و جایگزین این کار نیست.
- ریسک/اثر: مستندسازی و پیشنهاد معماری؛ تا قبل از مجوز جداگانه و آزمون‌های ایزوله هیچ رفتار عملیاتی تغییر نمی‌کند. اصل fail-closed، PAPER-only و human approval حفظ می‌شود.
- وضعیت پیش از اقدام: APPROVED; DOCS/BRANCH/PR ONLY; NO RUNTIME/GATEWAY/WORKFLOW/SECRET/PAPER/DISPATCH/MERGE.
- نتیجه و مدرک: در پایان همین رکورد با commit/PR/CI و read-back تکمیل خواهد شد.
- اقدام بعدی: نوشتن طرح معماری حداقلی، معیارهای پذیرش مثبت/منفی و مسیر مهاجرت مرحله‌ای؛ سپس CI و بازبینی. هرگونه تغییر runtime یا مرز مرکزی محافظت‌شده خارج از این مجوز است.
- وضعیت: RUNNING.
