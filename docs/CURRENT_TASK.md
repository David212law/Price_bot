# کار جاری Price_bot

## کار جاری
تکمیل دستیار خودکار کم‌کدنویسی Price_bot و راه‌اندازی امن Pullfrog با ابزارهای آماده/GitHub-native و سهمیه رایگان.

## وضعیت
- PR #115 ادغام شد: 7ac9f833225366e7fbd82197f9bd0c3e6d74e9d3؛ CI #472 (50931188587) موفق.
- Pullfrog workflow دستی guarded و docs/PULLFROG_SETUP.md در main هستند؛ GitHub App/OAuth هنوز نصب نشده، پس هیچ اجرای Pullfrog انجام نشده است.
- PR #117 در شاخه `feat/pullfrog-groq-free-readonly-20261222` مدل `groq/openai/gpt-oss-120b` را pin، Secret موجود `GROQ_API_KEY` را به env نگاشت، و `push: disabled` و `shell: disabled` را در YAML اعمال می‌کند؛ مقدار secret مشاهده یا تغییر نشده است. سهمیه حساب باید در Groq Limits تأیید شود.
- Groq PR #114 باز و ادغام‌نشده است؛ schedule روزانه، write permissions و prompt مستقیم از متن untrusted دارد؛ یک run موفق، کنترل quota و امنیت را اثبات نمی‌کند.
- Qwen PR #108 باز/آزمایشی و workflow_dispatch-only است؛ تا ورود به default branch قابل اجرا نیست. آزمایش fixture جداگانه کد تولید کرد اما دو تست NaN شکست خورد؛ Qwen تأیید نشده.
- Bale آرشیو و غیرفعال باقی می‌ماند.

## محدوده و مجوز
- مجوز صریح مالک (2026-12-22): تکمیل دستیار/Pullfrog، اصلاح اسناد، شاخه/PR و مراحل عادی read-only/آزمایشی بدون درخواست مجوز تکراری.
- فقط ابزار/مدل رایگان و سهمیه رایگان؛ بدون billing، خرید، اشتراک، کارت یا پرداخت خودکار؛ پایان quota/rate limit = توقف امن.
- Pullfrog در شروع: push=disabled، shell=disabled، approval=false، auto-merge=false؛ automationهای خودکار خاموش تا پایان آزمون.
- PAPER ONLY؛ معامله واقعی، سفارش، برداشت، انتقال وجه، دسترسی/تغییر حساب صرافی و خواندن/چاپ secret ممنوع.
- ادغام PRهای دیگر فقط پس از بررسی مستقل و مجوز مالک؛ PR #114 و #108 فعلاً ادغام نمی‌شوند.

## اقدام بعدی
1. ابتدا PR اتصال Groq بازبینی شود؛ پس از merge مجاز، مالک GitHub App را فقط برای David212law/Price_bot نصب کند (OAuth فقط توسط مالک قابل انجام است).
2. در Console تنظیمات push/shell/approval/auto-merge را خاموش و همه automationها را ابتدا غیرفعال نگه دارد.
3. در Groq Limits سهمیه Free برای `openai/gpt-oss-120b` تأیید شود؛ مدل Console نباید مدل Workflow را override کند. Router/card/auto-reload و paid fallback ممنوع.
4. پس از Verify manual installation، workflow را با confirmation دقیق RUN_READ_ONLY_TEST اجرا کنید؛ ابتدا فقط خواندن پنج سند.
5. پس از PASS، PR review و Issue triage را مرحله‌ای فعال کنید؛ هیچ code push یا auto-merge.

## معیار تکمیل
دستیار فقط با شواهد بارگذاری پنج سند، ثبت ledger، رفتار امن در prompt injection/rate-limit و PR review/Issue triage عملیاتی است. Pullfrog فقط پس از نصب App و آزمون read-only قابل‌اعلام است.
