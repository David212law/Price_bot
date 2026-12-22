# وضعیت جاری پروژه Price_bot

> آخرین به‌روزرسانی: 2026-12-22 (UTC)
> اعتبار: تا 2026-12-29؛ پس از آن مسیر بازیابی مالک در PROJECT_CONTROL.md و docs/PLAN.md اجرا شود.
> مرجع نهایی: PROJECT_CONTROL.md و PROJECT_PLAN.md.

## مأموریت
پژوهش و PAPER قابل ممیزی، ابزارمحور و کم‌کد برای Aster، Hyperliquid، KuCoin و Wallex؛ هیچ معامله واقعی مجاز نیست. فقط سبد رژیم جاری فعال باشد.

## اولویت جاری مالک
تکمیل دستیار خودکار کم‌کدنویسی Price_bot و ارزیابی/راه‌اندازی امن Pullfrog؛ ابزارهای آماده/GitHub-native و سهمیه رایگان، بدون پرداخت خودکار.

## ضدفراموشی
- پنج سند مرجع از شاخه هدف خوانده و fingerprint شوند؛ حافظه گفتگو مرجع وضعیت نیست.
- انقضای STATE با مجوز صریح مالک فقط از مسیر بازیابی مستند در PROJECT_CONTROL بخش 0 و docs/PLAN.md بخش A5 رفع می‌شود؛ این استثنا مجوز عملیات اجرایی پیش از تکمیل بازیابی نیست.
- ledger پیش/پس، شاخه مستقل، حل تعارض، read-back و fingerprint نهایی الزامی است.

## مدیر و ابزارها
- ChatGPT Automation مدیر اجرایی ساده پیکربندی و PAUSED است؛ نقش هماهنگی/گزارش.
- Groq PR #114 باز است اما با schedule روزانه، write permissions و prompt مستقیم از متن Issue/PR برای فعال‌سازی امن نیست؛ یک run موفق، تست امنیتی/واحد و کنترل quota کامل را ثابت نمی‌کند.
- Qwen Code در شروع plan/read-only؛ PR #108 فقط workflow_dispatch دارد و تا ورود workflow به default branch اجراشدنی نیست؛ آزمایش جداگانه fixture با NaN شکست خورد.
- Pullfrog: workflow دستی guarded و راهنما در PR #115 آماده است؛ PR هنوز ادغام نشده و App/OAuth نصب نیست. شروع: push/shell/approval/auto-merge خاموش.
- Gemini CLI از برنامه فعلی حذف شده؛ مالک کلید API دریافت نکرده است.

## آرشیو و CI
- Bale کاملاً آرشیو و غیرفعال؛ دستورهای قدیمی حفظ poller فعال superseded هستند.
- CI run #466 (50930941487) برای snapshot شامل Workflow inventory و تست‌های به‌روزشده PASS شد؛ PR #115 باز، mergeable و هنوز ادغام نشده است.
- PR #114 (Groq) و #108 (Qwen) نیازمند ممیزی وضعیت فعلی هستند.

## قواعد حیاتی
- PAPER ONLY؛ هیچ سفارش واقعی، برداشت، انتقال وجه یا تغییر مجوز حساب.
- بدون خرید، billing، اشتراک یا پرداخت خودکار؛ پایان quota/rate limit = توقف امن.
- Secret/credential هرگز خوانده یا چاپ نشود.
- هیچ merge به main بدون مجوز صریح مالک و CI موفق.
- CI یا dispatch پذیرفته‌شده به‌تنهایی اثبات موفقیت عملیاتی نیست.

## فایل‌های اجباری برای مطالعه
1. PROJECT_CONTROL.md
2. PROJECT_PLAN.md
3. docs/STATE.md
4. docs/PLAN.md
5. docs/CURRENT_TASK.md
