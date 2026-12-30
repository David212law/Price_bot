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
2. CURRENT_TASK فقط یک کار و یک اقدام بعدی داشته باشد.
3. STATE حداکثر 50 خط.
4. شکست/timeout/توقف در ledger ثبت شود.
5. Bale آرشیو و پروژه‌های مستقل جدا بمانند.
### A5. بازیابی
1. دستور صریح مالک برای بازیابی مستندات لازم است؛ دستور جاری مجوز محدود این بازیابی است.
2. ledger پیشینی، شاخه مستقل، خواندن پنج سند از main واحد و fingerprint.
3. حفظ نسخه کامل اسناد بزرگ در docs/history؛ خلاصه اجرایی بدون حذف تاریخچه.
4. رفع تعارض و همگام‌سازی STATE/CURRENT_TASK؛ read-back و fingerprint نهایی.
5. تا پایان بازیابی فقط تغییر محدود workflow/docs و CI غیرعملیاتی؛ بدون secret، billing، PAPER یا معامله.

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
- اولویت: Pullfrog برای PR review و Issue triage؛ CI Fixer فقط با Guard و محدودیت‌های ثبت‌شده.
- Groq openai/gpt-oss-120b مدل اصلی؛ Z.ai glm-4.7-flash fallback؛ Nabeghe فقط دستی. groq/compound در 2026-09-21 بازنشسته شد.
- هیچ Router، billing، paid fallback یا auto-reload؛ 402/429/quota/credential error یعنی توقف امن.
- سهمیه و هزینه جاری از نام پلن/مدل قابل استنتاج نیست؛ فقط log معتبر ملاک است.
- Gemini CLI به‌علت نبود API key کنار گذاشته شده؛ Hookdeck خارج از محدوده.

## E — Pullfrog
- PR #153 با merge commit 461ed4a65af011823e95311cfda2fd26b650af6c ادغام شده و Groq model برابر groq/compound است.
- Prompt منشن باید از inputs.prompt استفاده کند، مگر خالی یا RUN_READ_ONLY_TEST باشد؛ در آن حالت از context prompt استفاده شود. این انتخاب باید در هر سه مرحله Groq/Z.ai/Nabeghe اعمال شود.
- push restricted؛ shell disabled؛ Groq primary؛ Z.ai fallback؛ Nabeghe manual only.
- گزارش مالک از run #67 موفقیت 4m44s و کشف مسئله T1 را اعلام می‌کند؛ GitHub PR #153 comment به run 52610240847 لغوشده اشاره دارد. دو شاهد با هم خلط نشوند.
- validator فعلی T1 را به‌صورت marker متنی بررسی می‌کند، نه الزام heading مستقل ## T1؛ سند فعلی marker را دارد. خطای واقعی باید با log run مشخص شود.
- Issue #149 در run 52359489668 به‌علت Final gate fail شد؛ موفقیت label هنوز اثبات نشده است. پس از اصلاح Prompt و CI، آزمون مجدد انجام شود.
- auto-merge فقط با Guard سبز، همه checks سبز، head ثابت و مجوز معتبر؛ هیچ bypass.

## F — ایمنی
PAPER ONLY؛ بدون secret/credential/account/permission change، خرید، billing، معامله یا دور زدن branch protection. CI سبز به‌تنهایی اثبات عملکرد کامل نیست.
