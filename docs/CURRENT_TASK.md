# کار جاری Price_bot

## کار جاری
- عنوان: ممیزی ضدفراموشی داخلی تا حد قابل‌آزمون پیاده‌سازی شده؛ گیت مشترک اکنون پنج سند را می‌خواند، STATE را از نظر اعتبار/بودجه می‌سنجد و CURRENT_TASK را از نظر یکتایی و محتوای واقعی کنترل می‌کند. تمام entrypointهای عملیاتی و Workflow تشخیصی بررسی‌شده به این گیت متصل‌اند.
- PRهای #77 تا #80 ادغام شدند؛ آخرین CI مربوط به PR #80: run `50263993876` / job `155029341608`، 7 suite و 107 تست PASS.
- این مرحله هنوز از نظر عملیاتی کاملاً بسته نیست: cron زمان‌بندی‌شده Bale جدیدتری از run `50221023235` مشاهده نشده؛ پایداری تکرارشونده Z.ai و تبعیت عامل‌های خارجی هم اثبات نشده است.
- محدوده فعلی PAPER ONLY؛ هیچ سفارش واقعی، حساب، credential، Secret یا Workflow معاملاتی تغییر نکرده است.

## کار تکمیل‌شده
- PR #77: Gateway پیش از credential/network گیت پنج‌سندی را اجرا می‌کند؛ regression مستقیم fail-closed PASS؛ CI run `50262806699`، 7 suite/102 تست.
- PR #78: ثبت نهایی شواهد PR #77، STATE و CURRENT_TASK و ledger در main read-back شدند.
- PR #79: Groq/Z.ai diagnostic قبل از provider request پنج سند را می‌خواند؛ CI run `50263411317`، 7 suite/103 تست؛ push run `50263510795` با preflight PASS، Groq no-tools/tool-call PASS و Z.ai read-only fallback PASS؛ هیچ tool اجرا یا workflow dispatch نشد.
- PR #80: گیت CURRENT_TASK بخش‌های `## کار جاری` و `## اقدام بعدی` را دقیقاً یک‌بار، غیرخالی و غیر-placeholder می‌خواهد؛ تست‌های خالی/placeholder/تکراری و integration Health Monitor PASS؛ CI run `50263993876`، 7 suite/107 تست.
- E2E عادی Bale پس از PR #76 با شناسه `BALE-E2E-20261218-05` PASS_WITH_EVIDENCE؛ گزارش و ledger read-back؛ update_id=65، message_id=2071، status=completed، offset=66.
- زمان‌بندی: PAPER schedule `50232083022` success؛ downstream Bale `50232334935` success؛ Bale dispatch `50260111721` success؛ آخرین Bale schedule مشاهده‌شده `50221023235` در 03:57:34Z success.

## موارد باز
1. لایونِس cron Bale: Workflow فعال است، اما در فهرست schedule اجرای جدیدتری از `50221023235` دیده نشد؛ dispatch دستی و workflow_run موفق‌اند ولی جای schedule را نمی‌گیرند. باید اجرای schedule بعدی مستقلاً پایش شود؛ علت platform-side هنوز معلوم نیست.
2. Z.ai: پس از HTTP 429 و network error قبلی، probe زنده read-only در run `50263510795` موفق شد؛ یک موفقیت، پایداری تکرارشونده را ثابت نمی‌کند. تا چند اجرای مستقل موفق، fallback را پایدار اعلام نکن.
3. fault-injection زنده روی state تولیدی Bale انجام نشده است؛ تست‌های ایزوله CI بازیابی interrupted، timeout، عدم اجرای دوباره، شکست ارسال و ادامه صف جدید را پوشش می‌دهند. state واقعی تولیدی دستکاری نشود.
4. AGENTS/Copilot فقط عامل‌های سازگار را پوشش می‌دهند؛ برای هر عامل خارجی دیگر باید بارگذاری واقعی پنج سند جداگانه پیکربندی و آزموده شود. ChatGPT در هر جلسه کاری باید اسناد main را مستقیم بخواند؛ حافظه مکالمه مرجع وضعیت نیست.

## اقدام بعدی
تا پایش cron Bale و تعیین معیار پایداری Z.ai تکمیل نشده، T1/T3 و اتصال ابزارها شروع نشوند. در هر جلسه، پنج سند main را مستقیم بخوان؛ هر اقدام را پیش/پس در ledger ثبت و پس از تغییر از main read-back کن.
