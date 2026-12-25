# کار جاری Price_bot

## کار جاری
فعال‌سازی و اعتبارسنجی Pullfrog برای بازبینی خواندنی PRها؛ Hookdeck فعلاً متوقف و خارج از محدوده است.

## وضعیت
- GitHub App از قبل متصل است؛ مالک تأیید کرده providerهای Groq، Nabeghe و Z.ai رایگان‌اند.
- Workflow در main فعال است اما اجرای Pullfrog با actor= pullfrog[bot] به علت شرط confirmation/prompt دقیق، skipped شده است (run=51830984506).
- انتخاب سه provider در workflow موجود است؛ پیش‌فرض به Nabeghe/nabeghe-free تغییر می‌کند.
- پنج سند ضدفراموشی باید پیش از ساخت context کامل خوانده و اعتبارسنجی شوند.
- push و shell غیرفعال؛ contents:read؛ بدون schedule، Router، paid fallback، billing، auto-reload، approval و auto-merge.
- هیچ secret خوانده یا تغییر داده نمی‌شود؛ PAPER ONLY و بدون معامله.

## محدوده و ایمنی
- فعال‌سازی فقط برای actor رسمی pullfrog[bot] و اجرای خواندنی context/PR review است.
- اجرای دستی GitHub Actions همچنان به confirmation دقیق RUN_READ_ONLY_TEST نیاز دارد.
- در 429، 402، quota exhaustion، billing prompt یا credential error توقف امن؛ بدون retry یا fallback پولی.
- Hookdeck تا دستور بعدی مالک خارج از محدوده است.

## اقدام بعدی
اجرای یک PR review واقعی با Pullfrog و بررسی job/log برای تأیید موفقیت و نبود تغییرات نوشتنی.

## معیار تکمیل
1. Pullfrog run از actor رسمی اجرا شود، نه skipped.
2. context پنج سند کامل و معتبر باشد.
3. مدل انتخاب‌شده Nabeghe/nabeghe-free باشد.
4. job موفق و خروجی review ثبت شود؛ هیچ push/shell/write/billing انجام نشود.
