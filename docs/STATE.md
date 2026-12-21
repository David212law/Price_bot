# وضعیت جاری پروژه Price_bot

> آخرین بازبینی: 2026-12-22 (UTC)
> اعتبار: تا 2026-12-29؛ در تاریخ انقضا، مسیر بازیابی مالک در PROJECT_CONTROL.md و docs/PLAN.md اجرا شود.
> مرجع: پنج سند کنترل؛ این فایل خلاصه وضعیت است.

## مأموریت و اولویت جاری
- PAPER-only برای Aster، Hyperliquid، KuCoin و Wallex؛ معامله واقعی/برداشت/انتقال وجه ممنوع.
- اولویت مالک: تکمیل دستیار خودکار کم‌کدنویسی Price_bot و راه‌اندازی امن Pullfrog؛ سپس ابزارهای پژوهش.
- ابزارهای آماده/GitHub-native، رایگان و بدون پرداخت خودکار؛ پایان quota یا نیاز به billing = توقف امن.

## ضدفراموشی و بازیابی
- پنج سند مرجع پیش از اقدام خوانده و fingerprint می‌شوند؛ حافظه چت مرجع وضعیت نیست.
- STATE منقضی به‌تنهایی مانع مستندسازی بازیابیِ صریحاً مجازشده توسط مالک نیست؛ مسیر کامل در PROJECT_CONTROL بخش 0 و PLAN بخش A5 تعریف شده است.
- بازیابی: ledger پیشینی، شاخه مستقل، بازخوانی پنج سند، رفع تعارض، به‌روزرسانی STATE/CURRENT_TASK، ledger پسینی و read-back/fingerprint.
- تا پایان بازیابی، workflow اجرایی، provider call، PAPER و عملیات خارج از مستندسازی ممنوع است.

## مدیر و ابزارها
- ChatGPT Automation «مدیر اجرایی ساده Price_bot» پیکربندی و PAUSED است؛ هماهنگی/برنامه‌ریزی/پیگیری/گزارش.
- Groq assistant و workflowهای اجرایی در main آرشیو هستند؛ احیا فقط با PR و آزمون امنیتی/بودجه.
- Qwen Code: گزینه برنامه‌نویس آزمایشی، فقط plan/read-only در شروع؛ PR #108 طبق گزارش قبلی Draft و dispatch نشده، وضعیت باید دوباره بررسی شود.
- Pullfrog: هنوز نصب/متصل نیست؛ ابتدا GitHub OAuth/App نصب توسط مالک لازم است. شروع با push/shell/approval/auto-merge خاموش.
- Gemini CLI از برنامه فعلی حذف شده است؛ مالک اعلام کرده کلید API دریافت نشده.

## آرشیو و CI
- Bale کاملاً غیرفعال و در archive نگهداری می‌شود؛ هر دستور قدیمی حفظ poller فعال بی‌اعتبار است.
- فقط control_center_tests.yml در main به‌عنوان CI PR/manual شناخته شده؛ وضعیت live باید با GitHub بررسی شود.
- PR #114 (Groq) و PR #108 (Qwen) طبق گزارش قبلی باز/ادغام‌نشده بوده‌اند؛ قبل از هر تصمیم دوباره بررسی شوند.

## قواعد حیاتی
- PAPER ONLY؛ هیچ سفارش واقعی، برداشت، انتقال وجه یا تغییر مجوز حساب.
- بدون پرداخت/خرید/اشتراک/کارت؛ secrets هرگز خوانده یا چاپ نشوند.
- هیچ merge به main بدون مجوز صریح مالک؛ موفقیت فقط با CI/log/artifact واقعی.
- Pullfrog در شروع فقط review/triage محدود؛ code push، shell، approval و auto-merge خاموش.

## پنج سند مرجع
1. PROJECT_CONTROL.md
2. PROJECT_PLAN.md
3. docs/STATE.md
4. docs/PLAN.md
5. docs/CURRENT_TASK.md
