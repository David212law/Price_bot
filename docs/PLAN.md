# برنامه تفصیلی Price_bot

## مرجع و اولویت
PROJECT_CONTROL.md و PROJECT_PLAN.md مرجع تصمیم و هدف‌اند؛ STATE وضعیت و CURRENT_TASK اقدام بعدی را تعیین می‌کند. پنج سند باید از یک snapshot کامل خوانده شوند.

## A — ضدفراموشی
### A1. بودجه و منبع حقیقت
- prompt کل: هدف 18,000 و سقف 20,000 توکن.
- STATE ≤4,000 chars و ≤50 خط؛ این سند ≤4,500 chars؛ CURRENT_TASK ≤5,500 chars و دقیقاً یک کار/یک اقدام بعدی.
- اسناد بزرگ تاریخی در docs/history محفوظ‌اند؛ اسناد اجرایی باید خلاصه، جاری و بدون تعارض باشند.
### A2. مطالعه اجباری
- هر پنج سند کامل خوانده و fingerprint شوند؛ بدون truncate یا حدس.
- کنترل تاریخ، بودجه، تعارض، مجوز و کار جاری؛ سند نامعتبر یا مجوز نامشخص یعنی fail-closed.
- تغییر snapshot یعنی توقف امن.
### A3. دفتر و شاخه
- پیش/پس هر اقدام مهم در action_ledger ثبت شود: هدف، علت، محدوده، مجوز، ریسک، snapshot، پنج fingerprint، نتیجه، شواهد و commit/PR.
- تغییر مستندات فقط در شاخه مستقل؛ نسخه کامل اسناد حجیم قبل از خلاصه‌سازی حفظ شود.
### A4. معیار پذیرش
1. پنج سند و fingerprint از یک snapshot.
2. CURRENT_TASK فقط یک کار و یک اقدام بعدی دارد.
3. STATE حداکثر 50 خط.
4. شکست/timeout/توقف در ledger ثبت شود.
5. Bale آرشیو و پروژه‌های مستقل جدا بمانند.
### A5. بازیابی
1. دستور صریح مالک برای تغییر محدوده لازم است؛ دستور جاری مالک مجوز محدود این PR است.
2. ledger پیشینی، شاخه مستقل، خواندن پنج سند از main واحد و fingerprint.
3. رفع تعارض و همگام‌سازی STATE/CURRENT_TASK؛ read-back و fingerprint نهایی.
4. تا پایان CI، هیچ provider run یا PAPER اجرا نشود.

## B — PAPER ONLY
داده عمومی و معتبر چهار venue؛ تشخیص رژیم؛ کشف/اعتبارسنجی سبد چنداستراتژی؛ شبیه‌سازی با fee/spread/slippage/funding/liquidity. معامله واقعی، سفارش، برداشت و تغییر مجوز حساب ممنوع.

## C — مراحل T1 تا T8
- T1 ممیزی ابزارهای مستقل data/research/regime/validation/portfolio/execution/monitoring.
- T2 بررسی پلن/هزینه؛ خرید ممنوع پیش‌فرض.
- T3 داده عمومی read-only چهار venue و ثبت freshness/schema/gaps.
- T4 benchmark تکرارپذیر research/backtest/regime.
- T5 portfolio/risk و سبد رژیم‌محور.
- T6 PAPER event-driven با مدل کامل هزینه.
- T7 چرخه PAPER برای هر venue/market type.
- T8 OOS/holdout و پایش بلندمدت؛ live-readiness بدون مدرک ممنوع.

## D — دستیار و هزینه
- Pullfrog برای بازبینی PR، برچسب‌گذاری Issue و اصلاح CI، فقط با task دستی و تأیید مالک.
- Groq primary → Z.ai fallback؛ Nabeghe فقط manual. هیچ Router، billing، paid fallback یا auto-reload.
- رایگان‌بودن اعلام‌شده جایگزین اثبات quota نیست؛ 402/429/quota/credential error یعنی توقف امن.
- Gemini CLI به‌علت نبود API key کنار گذاشته شده؛ Hookdeck خارج از محدوده.

## E — Pullfrog
- محدوده مورد تأیید: PR review، Issue labeling و CI fixing در workflow_dispatch دستی با تأیید مالک.
- PR #154 باز است؛ سه provider باید همان prompt کنترل‌شده‌ای را دریافت کنند که context پنج‌سندی را به task مالک متصل می‌کند.
- workflow_dispatch تنها trigger است؛ هیچ issue_comment/pull_request trigger جدیدی اضافه نشود.
- push restricted؛ shell disabled؛ بدون approve/merge، secret/permission/Ruleset/billing/account changes.
- Provider: Groq primary، Z.ai fallback، Nabeghe manual؛ خطای quota/402/429/credential یعنی توقف امن.
- PR جدید فقط پس از CI و بررسی diff؛ merge به main نیازمند تأیید صریح جداگانه مالک است.

## F — ایمنی
PAPER ONLY؛ بدون secret/credential/account/permission change، خرید، billing، معامله یا دور زدن branch protection. CI سبز به‌تنهایی اثبات عملکرد کامل نیست.
