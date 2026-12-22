# وضعیت جاری پروژه Price_bot

> آخرین به‌روزرسانی: 2026-12-22 (UTC)
> اعتبار: تا 2026-12-29؛ پس از آن مسیر بازیابی مالک در PROJECT_CONTROL.md و docs/PLAN.md اجرا شود.
> مرجع نهایی: PROJECT_CONTROL.md و PROJECT_PLAN.md.

## مأموریت
پژوهش و PAPER قابل ممیزی، ابزارمحور و کم‌کد برای Aster، Hyperliquid، KuCoin و Wallex؛ هیچ معامله واقعی مجاز نیست. فقط سبد رژیم جاری فعال باشد.

## اولویت جاری مالک
تکمیل دستیار خودکار کم‌کدنویسی Price_bot و راه‌اندازی امن Pullfrog؛ ابزارهای آماده/GitHub-native و سهمیه رایگان، بدون پرداخت خودکار.

## ضدفراموشی
- پنج سند مرجع از شاخه هدف خوانده و fingerprint شوند؛ حافظه گفتگو مرجع وضعیت نیست.
- انقضای STATE با مجوز صریح مالک فقط از مسیر بازیابی مستند در PROJECT_CONTROL بخش 0 و docs/PLAN.md بخش A5 رفع می‌شود؛ این استثنا مجوز عملیات اجرایی پیش از تکمیل بازیابی نیست.
- ledger پیش/پس، شاخه مستقل، حل تعارض، read-back و fingerprint نهایی الزامی است.

## مدیر و ابزارها
- PR #117 با Squash در 2026-12-22 به main ادغام شد؛ merge commit=`139c42cdf05346c0d26c290024a6581962000df6`. Workflow مدل `groq/openai/gpt-oss-120b` را pin و `push: disabled` و `shell: disabled` را اعمال می‌کند.
- Secret موجود `GROQ_API_KEY` فقط به env همان step نگاشت شده؛ مقدار آن خوانده/چاپ/تغییر نشده است. Groq Free سهمیه محدود دارد و مقدار واقعی حساب باید در Groq Limits بررسی شود.
- مالک اعلام کرده GitHub App قبلاً نصب شده؛ Pullfrog bot پس از آماده‌سازی PR #117 پیام آغاز فعالیت و لینک workflow-run ثبت کرد. جزئیات run، نتیجه review و مصرف مدل از این اتصال تأیید نشدند؛ هیچ review submission یا inline thread قابل مشاهده نبود.
- ChatGPT Automation مدیر اجرایی ساده پیکربندی و PAUSED است؛ نقش هماهنگی/گزارش.
- Groq PR #114 باز و ادغام‌نشده است؛ schedule روزانه، write permissions و prompt مستقیم از متن Issue/PR دارد و برای ادغام امن نیست.
- Qwen PR #108 باز/آزمایشی و workflow_dispatch-only است؛ آزمایش fixture جداگانه با NaN شکست خورد؛ Qwen تأیید نشده.
- Pullfrog manual-only workflow و راهنمای نصب در main هستند؛ App طبق اعلام مالک نصب شده و پاسخ bot به رویداد PR دیده شد، اما اجرای read-only موفق هنوز اثبات نشده است.
- Gemini CLI از برنامه فعلی حذف شده؛ مالک کلید API دریافت نکرده است.

## آرشیو و CI
- Bale کاملاً آرشیو و غیرفعال؛ دستورهای قدیمی حفظ poller فعال superseded هستند.
- PR #115 با commit 7ac9f833225366e7fbd82197f9bd0c3e6d74e9d3 در main ادغام شد.
- CI run #472 (50931188587) موفق شد؛ شامل گیت اسناد، تست‌های inventory و compile بود.
- Pullfrog فقط با workflow_dispatch و confirmation دقیق RUN_READ_ONLY_TEST؛ بدون schedule یا trigger خودکار.

## قواعد حیاتی
- PAPER ONLY؛ هیچ سفارش واقعی، برداشت، انتقال وجه یا تغییر مجوز حساب.
- بدون خرید، billing، اشتراک یا پرداخت خودکار؛ پایان quota/rate limit = توقف امن.
- Secret/credential هرگز خوانده یا چاپ نشود.
- code push، shell، approval و auto-merge در Pullfrog خاموش؛ PR review/Issue triage فقط پس از آزمون read-only.
- CI یا dispatch پذیرفته‌شده به‌تنهایی اثبات موفقیت عملیاتی نیست.

## فایل‌های اجباری برای مطالعه
1. PROJECT_CONTROL.md
2. PROJECT_PLAN.md
3. docs/STATE.md
4. docs/PLAN.md
5. docs/CURRENT_TASK.md
