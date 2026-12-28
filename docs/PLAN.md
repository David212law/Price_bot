# برنامه تفصیلی Price_bot

## مرجع و اولویت
PROJECT_CONTROL.md و PROJECT_PLAN.md مرجع تصمیم و هدف‌اند؛ STATE وضعیت و CURRENT_TASK اقدام بعدی را تعیین می‌کند. پنج سند باید از یک snapshot کامل خوانده شوند.

## A — ضدفراموشی
### A1. بودجه و منبع حقیقت
- prompt کل: هدف 18,000 و سقف 20,000 توکن.
- STATE ≤4,000 chars و ≤50 خط؛ این سند ≤4,500 chars؛ CURRENT_TASK ≤5,500 chars و دقیقاً یک کار/یک اقدام بعدی.
- اسناد بزرگ تاریخی در docs/history محفوظ‌اند؛ اسناد اجرایی باید خلاصه، جاری و بدون تعارض باشند.
### A2. گیت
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
3. حفظ نسخه کامل اسناد بزرگ در docs/history؛ خلاصه اجرایی بدون حذف سابقه.
4. رفع تعارض و همگام‌سازی STATE/CURRENT_TASK؛ read-back و fingerprint نهایی.
5. تا پایان بازیابی فقط مستندسازی و CI غیرعملیاتی؛ workflow اجرایی، provider call و PAPER ممنوع.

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
- اولویت: مدیر GitHub کم‌کدنویسی؛ Pullfrog review سپس Issue Triage و CI Fixer.
- Groq/Nabeghe/Z.ai طبق انتخاب مالک؛ هیچ Router، billing، paid fallback یا auto-reload.
- رایگان‌بودن اعلام‌شده جایگزین اثبات quota نیست؛ 402/429/quota/credential error یعنی توقف امن.
- Gemini CLI به‌علت نبود API key کنار گذاشته شده؛ Hookdeck خارج از محدوده.

## E — Pullfrog و Guard
- PR #143 بازیابی مستندات ادغام شد؛ پنج سند از main واحد بازخوانی و در بودجه تأیید شدند.
- PR #142 قدیمی superseded شد تا تغییرات مستنداتی قدیمی آن روی main بازیابی‌شده بازنویسی نشود.
- PR #144 از main تازه ساخته شده و شامل Guard و Pullfrog workflow است؛ Guard پنج سند اجباری، action ledger، docs/history و مسیرهای محافظت‌شده را برای عامل Pullfrog مسدود می‌کند.
- هر سه provider: push=restricted و shell=disabled؛ auto فقط Groq→Nabeghe؛ Z.ai فقط انتخاب دستی.
- Ruleset موقتاً فقط pullfrog را required می‌کند؛ پس از موفقیت checkهای PR #144، guard باید دوباره required شود و هر دو check قبل از merge سبز باشند.
- تا merge، تغییرات PR #144 روی main فعال محسوب نمی‌شوند.

## F — ایمنی
PAPER ONLY؛ بدون secret/credential/account/permission change، خرید، billing، معامله یا دور زدن branch protection. CI سبز به‌تنهایی اثبات عملکرد کامل نیست.
