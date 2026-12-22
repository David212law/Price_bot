# کار جاری Price_bot

## کار جاری
تکمیل دستیار خودکار کم‌کدنویسی Price_bot و راه‌اندازی امن Pullfrog با ابزارهای آماده/GitHub-native و سهمیه رایگان.

## وضعیت
- PR #115 ادغام شد: 7ac9f833225366e7fbd82197f9bd0c3e6d74e9d3؛ CI #472 (50931188587) موفق.
- Pullfrog workflow دستی guarded و docs/PULLFROG_SETUP.md در main هستند. مالک اعلام کرده GitHub App قبلاً نصب شده؛ Pullfrog bot پس از آماده‌شدن PR #117 یک پیام آغاز فعالیت و لینک workflow-run گذاشت، اما جزئیات run/نتیجه review از این اتصال قابل تأیید نبود.
- PR #117 با Squash در commit `139c42cdf05346c0d26c290024a6581962000df6` ادغام شد. مدل `groq/openai/gpt-oss-120b` pin شده، `push: disabled` و `shell: disabled` در YAML اعمال شده و `GROQ_API_KEY` فقط به env همان step map شده؛ مقدار secret خوانده/چاپ/تغییر نشده است. CI run `51042276643` روی آخرین head PR موفق شد. سهمیه واقعی حساب Groq هنوز باید در Limits تأیید شود.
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
1. وضعیت تنظیمات Console و سهمیه Free طبق تأیید مالک ثبت شده، اما از اتصال GitHub مستقلاً قابل راستی‌آزمایی نیست؛ پیش از آزمون، مدل/سهمیه را در داشبورد Groq دوباره کنترل کند.
2. دو لینک workflow-run مربوط به پاسخ Pullfrog به PR #117 و PR #119 (شناسه‌ها در action_ledger) از اتصال فعلی قابل مشاهده نیستند؛ مالک باید در داشبورد Pullfrog نتیجه، مدل/مصرف و هزینه هر دو را بررسی کند.
3. تا روشن‌شدن جزئیات runهای قبلی و تأیید سهمیه/هزینه رایگان، آزمون دستی `RUN_READ_ONLY_TEST` اجرا نشود. پس از رفع این مانع، فقط آزمون read-only با prompt پنج سند و confirmation دقیق اجرا شود؛ در 429/quota/billing/هزینه نامعلوم فوراً توقف.
4. پس از PASS مستقل، PR review و Issue triage مرحله‌ای ارزیابی شوند؛ code push، shell، approval و auto-merge همچنان خاموش بمانند.

## معیار تکمیل
دستیار فقط با شواهد بارگذاری پنج سند، ثبت ledger، رفتار امن در prompt injection/rate-limit و PR review/Issue triage عملیاتی است. Pullfrog فقط پس از نصب App و آزمون read-only قابل‌اعلام است.
