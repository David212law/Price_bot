# کار جاری Price_bot

## کار جاری
- عنوان: بستن ممیزی ضدفراموشی قبل از ورود به هر اتصال ابزار. PR #77 برای گیت مستقیم Bale و قرارداد عامل‌ها ساخته شد؛ CI run `50262521482` موفق است (7 suite، 102 تست). پس از merge، read-back مستقیم از main و تکمیل نهایی دفتر الزامی است.
- محدوده مجاز این مرحله: فقط گیت مطالعه اسناد، دفتر ممیزی، دستورالعمل عامل‌ها، آزمون‌ها و پایش وضعیت Workflowها؛ بدون تغییر مسیر معاملاتی، Secret، حساب، credential، یا اجرای PAPER جدید.
- شواهد مبنا: پنج سند از main در آغاز ممیزی خوانده شدند؛ مجموع 206,995 کاراکتر. PR #77 تغییرات را در شاخه مستقل نگه داشته است.

## کار تکمیل‌شده
- PRهای #67 تا #76 ادغام شدند؛ Gateway journal/recovery، Health Monitor fail-closed، fallback محدود schema، deterministic audit و ذخیره/read-back گزارش در CI پیاده‌سازی شدند.
- E2E عادی Bale پس از PR #76 با شناسه `BALE-E2E-20261218-05` PASS_WITH_EVIDENCE؛ گزارش و ledger از main read-back شدند؛ update_id=65، message_id=2071، status=completed، offset=66.
- ممیزی entrypointها: control_center، health_monitor، trade_reporting_agent و automated_regime_paper گیت پنج‌سندی دارند؛ شکاف مستقیم `bale_gateway.py` در PR #77 اصلاح و با regression test اثبات شد.
- `AGENTS.md` اضافه و `.github/copilot-instructions.md` همسو شد؛ برای عامل‌های ناسازگار، بارگذاری جداگانه لازم است و تبعیت جهانی ادعا نمی‌شود.
- CI PR #77: run `50262521482`، job `155024439789`، 7 suite و 102 تست موفق؛ آزمون جدید `test_main_fails_closed_before_polling_when_project_documents_are_invalid` اجرا و PASS شد.
- زمان‌بندی‌ها: automated PAPER run `50232083022` success؛ Bale downstream `50232334935` success؛ آخرین Bale schedule مشاهده‌شده `50221023235` در 03:57:34Z success؛ dispatch دستی `50260111721` در 08:48Z success. در فهرست جدیدتر schedule، اجرای Bale جدیدتری مشاهده نشد.

## موارد باز
1. PR #77 پس از موفقیت CI باید merge و تمام فایل‌های تغییرکرده از main دوباره خوانده شوند.
2. سلامت cron درگاه Bale: تا زمان ممیزی، اجرای schedule جدیدتر از `50221023235` مشاهده نشد؛ اجرای workflow_run و workflow_dispatch موفق‌اند. اجرای schedule بعدی باید پایش شود؛ اگر همچنان غایب بود، موضوع زمان‌بندی GitHub است و نباید با موفقیت dispatch دستی پوشانده شود.
3. Z.ai live fallback به‌علت HTTP 429 و سپس `zhipu_NETWORK_ERROR` همچنان OPEN است؛ retry نامحدود یا fallback به schema نوشتنی ممنوع. مسیر deterministic audit مستقل از LLM کار می‌کند.
4. fault-injection زنده روی state تولیدی Bale انجام نشده است؛ تست‌های ایزوله Gateway شامل interrupted_not_replayed، timeout، عدم اجرای دوباره، شکست ارسال و ادامه صف جدید در CI پوشش داده شده‌اند. برای ایمنی، state واقعی تولیدی دستکاری نشود.
5. AGENTS/Copilot فقط عامل‌های سازگار را پوشش می‌دهند؛ برای هر عامل خارجی دیگر باید روش بارگذاری واقعی پنج سند جداگانه پیکربندی و آزموده شود. ChatGPT نیز در هر جلسه کاری باید اسناد main را مستقیم بخواند؛ حافظه مکالمه مرجع وضعیت نیست.

## اقدام بعدی
پس از merge PR #77، پنج سند مرجع، AGENTS.md، دستورالعمل Copilot، Gateway، regression test و action ledger را از main read-back کن؛ سپس آزمون پذیرش نهایی ضدفراموشی را فقط با شواهد اجرا ببند. تا آن زمان T1/T3 و اتصال ابزارها شروع نشوند. Z.ai و لایونِس cron Bale صریحاً OPEN بمانند.
