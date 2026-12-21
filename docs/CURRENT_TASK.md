# کار جاری Price_bot

## کار جاری
تکمیل دستیار خودکار کم‌کدنویسی Price_bot و ارزیابی/راه‌اندازی امن Pullfrog با ابزارهای آماده/GitHub-native و سهمیه رایگان.

## وضعیت
- اسناد حاکمیتی در PR #115 روی شاخه مستقل به‌روزرسانی شده‌اند؛ CI آخرین head شکست خورده و علت آن ناسازگاری markerهای STATE/CURRENT_TASK با parser مستند است.
- Groq در main آرشیو است؛ PR #114 باید از نظر امنیت، بودجه، triggerها و وضعیت CI ممیزی شود.
- Qwen Code در حالت plan/read-only ارزیابی می‌شود؛ PR #108 باید از نظر علت شکست‌های قبلی و مصرف quota بررسی شود.
- Pullfrog: Workflow دستی guarded و راهنمای docs/PULLFROG_SETUP.md در PR #115 آماده شده؛ OAuth و نصب GitHub App فقط توسط مالک در حساب GitHub انجام می‌شود.
- Bale آرشیو و غیرفعال باقی می‌ماند.

## محدوده و مجوز
- مجوز صریح مالک (2026-12-22): اصلاح اسناد، شاخه/PR، ممیزی read-only و مراحل عادی برنامه دستیار/Pullfrog بدون درخواست مجوز تکراری.
- فقط ابزار/مدل رایگان و سهمیه رایگان؛ بدون billing، خرید، اشتراک یا پرداخت خودکار؛ پایان quota/rate limit = توقف امن.
- Pullfrog ابتدا فقط review/triage؛ code push، shell، approval و auto-merge خاموش.
- PAPER ONLY؛ معامله واقعی، سفارش، برداشت، انتقال وجه، دسترسی/تغییر حساب صرافی و خواندن/چاپ secret ممنوع.
- هیچ merge به main بدون مجوز صریح مالک و CI موفق.

## اقدام بعدی
1. رفع ناسازگاری اسناد با گیت پنج‌سندی و اجرای CI مجدد از طریق commit اصلاحی.
2. ممیزی PR #114 و #108 و ثبت شواهد/موانع در action_ledger.
3. تکمیل PR #115 شامل Workflow دستی Pullfrog و راهنمای نصب؛ پس از نصب App توسط مالک، فقط آزمون read-only با confirmation دقیق اجرا شود.
4. ساخت PRهای مستقل و آزمون read-only؛ بدون dispatch ابزارهای اجرایی/Provider تا عبور گیت‌ها.
5. ارائه گزارش پذیرش فقط با شواهد واقعی PR review، Issue triage، گزارش‌دهی، prompt-injection و توقف quota.

## معیار تکمیل
دستیار فقط با اثبات بارگذاری پنج سند، ثبت ledger، رفتار امن در prompt injection/rate-limit و PR review/Issue triage عملیاتی محسوب می‌شود. Pullfrog فقط پس از نصب توسط مالک و آزمون read-only قابل‌اعلام است.
