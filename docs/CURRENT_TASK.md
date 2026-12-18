# کار جاری Price_bot

## کار جاری
- عنوان: ممیزی ضدفراموشی داخلی تکمیل و PR #77 ادغام شد. merge commit: `059ca702c77eba528488d88731cf804e0ae46994`.
- گیت پنج‌سندی اکنون در تمام پنج entrypoint عملیاتی بررسی‌شده برقرار است: control_center، health_monitor، trade_reporting_agent، automated_regime_paper و bale_gateway؛ Gateway پیش از credential و شبکه گیت را اجرا می‌کند.
- CI نهایی PR #77: run `50262806699` / job `155025386347`؛ 7 suite و 102 تست PASS؛ regression مستقیم Gateway در log اجرا PASS. فایل‌های تغییرکرده از main read-back شدند.
- قرارداد عامل‌ها: `AGENTS.md` برای عامل‌های سازگار و `.github/copilot-instructions.md` برای Copilot؛ عامل‌های دیگر باید جداگانه پیکربندی و آزموده شوند. تبعیت خودکار جهانی یا حذف مطلق خطا ادعا نمی‌شود.
- محدوده فعلی همچنان PAPER ONLY؛ هیچ workflow معاملاتی، secret، حساب، credential، PAPER run جدید یا سفارش تغییر/اجرا نشده است.

## کار تکمیل‌شده
- PRهای #67 تا #76: Gateway journal/recovery، Health Monitor fail-closed، fallback محدود schema، deterministic audit و ذخیره/read-back گزارش.
- E2E عادی Bale پس از PR #76 با شناسه `BALE-E2E-20261218-05` PASS_WITH_EVIDENCE؛ گزارش و ledger از main read-back؛ update_id=65، message_id=2071، status=completed، offset=66.
- PR #77: گیت مستقیم Gateway، regression test، AGENTS.md، Copilot instructions و به‌روزرسانی اسناد ضدفراموشی؛ CI نهایی 102 تست موفق.
- ممیزی زمان‌بندی: PAPER schedule run `50232083022` success؛ downstream Bale `workflow_run` `50232334935` success؛ آخرین Bale schedule مشاهده‌شده `50221023235` در 03:57:34Z success؛ dispatch دستی `50260111721` در 08:48Z success.

## موارد باز
1. لایونِس cron درگاه Bale: در فهرست تازه‌تر schedule، اجرای Bale جدیدتر از `50221023235` مشاهده نشد؛ workflow_run و workflow_dispatch موفق‌اند. این را نباید با موفقیت dispatch دستی حل‌شده تلقی کرد؛ اجرای schedule بعدی باید پایش شود.
2. Z.ai live fallback به‌علت HTTP 429 و سپس `zhipu_NETWORK_ERROR` همچنان OPEN است؛ retry نامحدود یا fallback به schema نوشتنی ممنوع. مسیر deterministic audit مستقل از LLM کار می‌کند.
3. fault-injection زنده روی state تولیدی Bale انجام نشده است؛ تست‌های ایزوله CI بازیابی interrupted، timeout، عدم اجرای دوباره، شکست ارسال و ادامه صف جدید را پوشش می‌دهند. state واقعی تولیدی دستکاری نشود.
4. AGENTS/Copilot فقط عامل‌های سازگار را پوشش می‌دهند؛ برای هر عامل خارجی دیگر باید بارگذاری واقعی پنج سند جداگانه پیکربندی و آزموده شود. ChatGPT در هر جلسه کاری باید اسناد main را مستقیم بخواند؛ حافظه مکالمه مرجع وضعیت نیست.

## اقدام بعدی
تا بسته‌شدن موارد باز ضدفراموشی (به‌ویژه پایش cron Bale و تعیین تکلیف Z.ai)، اتصال ابزارهای جدید و ادامه T1/T3 شروع نشود. پس از آن، فقط با شواهد مستقیم main و به‌روزرسانی STATE/CURRENT_TASK وارد مرحله بعد شو.
