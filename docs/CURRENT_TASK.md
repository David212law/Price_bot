# کار جاری Price_bot

## کار جاری
تکمیل دستیار خودکار کم‌کدنویسی Price_bot و ارزیابی/راه‌اندازی امن Pullfrog با ابزارهای آماده/GitHub-native و سهمیه رایگان.

## وضعیت
- PR #115 شامل اصلاح حاکمیت، بازیابی STATE، Workflow دستی Pullfrog، راهنمای نصب و هماهنگ‌سازی inventory است؛ CI run #466 (50930941487) روی snapshot آزموده‌شده PASS شد. PR باز و mergeable=true است، اما هنوز ادغام نشده.
- Groq PR #114 ممیزی شد: schedule روزانه، permissions نوشتن PR/Issue، prompt مستقیم از متن untrusted و نبود preflight بودجه/تست واحد؛ یک run موفق است ولی PR برای ادغام امن نیست.
- Qwen PR #108 فقط workflow_dispatch دارد و تا ورود به default branch قابل dispatch نیست؛ آزمایش جداگانه Qwen روی fixture کد ساخت اما تست مستقل دو ورودی NaN را رد نکرد؛ Qwen هنوز تأیید نشده.
- Pullfrog: Workflow دستی guarded و راهنمای docs/PULLFROG_SETUP.md در PR #115 آماده شده؛ App/OAuth و انتخاب مدل با سهمیه رایگان هنوز انجام نشده و فقط مالک می‌تواند App را نصب کند.
- Bale آرشیو و غیرفعال باقی می‌ماند.

## محدوده و مجوز
- مجوز صریح مالک (2026-12-22): اصلاح اسناد، شاخه/PR، ممیزی read-only و مراحل عادی برنامه دستیار/Pullfrog بدون درخواست مجوز تکراری.
- فقط ابزار/مدل رایگان و سهمیه رایگان؛ بدون billing، خرید، اشتراک یا پرداخت خودکار؛ پایان quota/rate limit = توقف امن.
- Pullfrog ابتدا فقط review/triage؛ code push، shell، approval و auto-merge خاموش.
- PAPER ONLY؛ معامله واقعی، سفارش، برداشت، انتقال وجه، دسترسی/تغییر حساب صرافی و خواندن/چاپ secret ممنوع.
- هیچ merge به main بدون مجوز صریح مالک و CI موفق.

## اقدام بعدی
1. PR #115 را پس از بررسی وضعیت checks و مجوز ادغام مالک به main منتقل کنید؛ تا آن زمان تغییرات شاخه‌ای‌اند.
2. PR #114 را به نسخه امن manual/read-only بازطراحی کنید یا از مسیر Groq در Pullfrog استفاده کنید؛ schedule و write permissions فعلی قابل قبول نیست.
3. PR #108 و آزمایش Qwen را با اصلاح fixture و تست مستقل تکمیل کنید؛ هیچ provider call بدون سهمیه رایگان تأییدشده.
4. تنها گام بیرونی باقیمانده برای Pullfrog: مالک GitHub App/OAuth را نصب کند؛ سپس تنظیمات رایگان و آزمون دستی read-only.
5. پس از PASS، PR review و Issue triage را مرحله‌ای فعال و با شواهد ثبت کنید.

## معیار تکمیل
دستیار فقط با اثبات بارگذاری پنج سند، ثبت ledger، رفتار امن در prompt injection/rate-limit و PR review/Issue triage عملیاتی محسوب می‌شود. Pullfrog فقط پس از نصب توسط مالک و آزمون read-only قابل‌اعلام است.
