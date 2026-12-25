# وضعیت جاری پروژه Price_bot

> آخرین به‌روزرسانی: 2026-12-25 (UTC)
> اعتبار: تا 2026-12-29؛ پس از آن مسیر بازیابی PROJECT_CONTROL.md و docs/PLAN.md اجرا شود.
> مرجع نهایی: PROJECT_CONTROL.md و PROJECT_PLAN.md.

## مأموریت
پژوهش و PAPER قابل ممیزی برای Aster، Hyperliquid، KuCoin و Wallex؛ هیچ معامله واقعی مجاز نیست؛ فقط PAPER. فقط سبد رژیم جاری فعال باشد.

## اولویت جاری مالک
فعال‌سازی Pullfrog برای PR review خواندنی و سپس Issue triage؛ مالک تأیید کرده GitHub App متصل و providerها رایگان‌اند. Hookdeck فعلاً خارج از محدوده است.

## ضدفراموشی
- پیش از هر اقدام، پنج سند مرجع از یک snapshot خوانده و fingerprint شوند.
- ledger پیش/پس، شاخه مستقل، read-back و ثبت خطا/توقف الزامی است.
- انقضای STATE فقط از مسیر بازیابی مستند بخش 0 در PROJECT_CONTROL و A5 در docs/PLAN رفع می‌شود.

## مدیر و Pullfrog
- PR #132 در 2026-12-25 با squash ادغام شد؛ merge commit: 7ebd4d5aecb00883ed2f411b721eaefea8720bb2.
- Workflow اصلی: .github/workflows/pullfrog.yml؛ فقط workflow_dispatch؛ confirmation دقیق RUN_READ_ONLY_TEST؛ contents:read؛ push و shell غیرفعال؛ بدون schedule، Router، paid fallback یا auto-merge.
- انتخاب دستی provider در workflow موجود است: Groq پیش‌فرض، Nabeghe با nabeghe/free، و Z.ai با glm-4.7-flash. این نگاشت‌ها صرفاً تنظیمات‌اند؛ وجود/اعتبار secretها یا quota حساب از روی آن‌ها اثبات نمی‌شود.
- نام secretهای mapشده: GROQ_API_KEY، NANBEIGE_API_KEY و ZHIPU_API_KEY. هیچ مقدار secret خوانده، چاپ یا تغییر داده نشده است.
- Nabeghe/free به توکن هدیه همان گروه محدود است، اما موجودی حساب نامعلوم است؛ سهمیه رایگان و هزینه Z.ai نیز تأیید نشده است. سهمیه باقی‌مانده Groq و هزینه/مصرف تاریخی Pullfrog هم نامعلوم است.
- CI واحدهای PR #132 روی head نهایی پیش از ادغام موفق بود (run=51829465410). Pullfrog auto-check به علت superseded شدن skipped شد (run=51829467905)؛ اجرای مدل، inference، مصرف توکن یا هزینه اثبات نشده است.
- آزمایش قدیمی Pullfrog run=51050805318 با HTTP 413 شکست خورد: درخواست 13,172 توکن در برابر سقف 8,000 TPM؛ رفع قطعی این محدودیت با CI یا فشرده‌سازی prompt اثبات نشده است.
- PR #129 بسته و ادغام‌نشده است. PR #121 باز/Draft و مستقل؛ PR #114 Groq باز و ناامن برای ادغام؛ PR #108 Qwen باز/Draft و تأییدنشده. Gemini حذف؛ Bale آرشیو و غیرفعال.
- تصمیم تکمیلی مالک 2026-12-25: actor رسمی pullfrog[bot] می‌تواند job خواندنی را اجرا کند؛ اجرای دستی همچنان confirmation دقیق RUN_READ_ONLY_TEST می‌خواهد. پیش‌فرض Nabeghe/nabeghe-free؛ Groq و Z.ai فقط انتخاب دستی. در 429/402/quota/billing/credential failure توقف امن.

## نظارت GitHub و Hookdeck
- Hookdeck project=Event Gateway Starter؛ منبع GitHub به نام price-bot-ci موجود و exposed است.
- Event price-bot-ci.price_bot_repo_failure در دسترس است و subscriber باید head_branch=main و conclusion=failure را فیلتر کند؛ event اختصاصی main failure فعلاً available=false است.
- هیچ subscription، connection یا destination فعال/تعریف‌شده‌ای وجود ندارد؛ 20 درخواست اخیر به‌دلیل NO_CONNECTION رد شده‌اند. بنابراین اعلان/نظارت خودکار از Hookdeck هنوز فعال نیست.
- برای تکمیل، مقصد واقعی اعلان و روش subscription باید مشخص و تأیید شود؛ URL یا مقصد حدس زده نشود.

## قواعد حیاتی
- PAPER ONLY؛ هیچ سفارش واقعی، برداشت، انتقال وجه یا تغییر مجوز حساب.
- هیچ secret/credential خوانده یا چاپ نشود.
- خرید، billing، اشتراک، کارت، auto-reload و fallback پولی ممنوع.
- CI سبز یا پیام آغازین bot به‌تنهایی اثبات اجرای موفق مدل یا review نیست.

## فایل‌های اجباری برای مطالعه
1. PROJECT_CONTROL.md
2. PROJECT_PLAN.md
3. docs/STATE.md
4. docs/PLAN.md
5. docs/CURRENT_TASK.md
