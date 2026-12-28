# برنامه تفصیلی Price_bot

## مرجع و اولویت
تصمیم مالک در PROJECT_CONTROL.md و PROJECT_PLAN.md مقدم است. STATE وضعیت و CURRENT_TASK کار جاری را تعیین می‌کند؛ حافظه گفتگو مرجع نیست.

## A — ضدفراموشی
- پنج سند از یک snapshot؛ پیش از هر اقدام کامل خوانده، fingerprint و اعتبارسنجی شوند.
- STATE حداکثر 50 خط؛ CURRENT_TASK دقیقاً یک کار و یک اقدام بعدی.
- سند مفقود/خالی/ناخوانا/متناقض/منقضی/بیش‌ازبودجه یا مجوز نامشخص → توقف fail-closed و ثبت blocker.
- انقضای STATE فقط از مسیر A5 در PROJECT_CONTROL بازیابی شود؛ تا پایان بازیابی workflow اجرایی، provider call و PAPER ممنوع.
- سقف‌ها: STATE=4,000، PLAN=4,500 و CURRENT_TASK=5,500 کاراکتر؛ prompt هدف 18,000 و سقف 20,000.
- پیش/پس هر اقدام مهم در action_ledger ثبت شود: هدف، علت، محدوده، مجوز، ریسک، نتیجه، شواهد، commit و پنج fingerprint. تغییر snapshot موجب توقف است.
- آزمون پذیرش: گیت پنج‌سندی، اعتبار CURRENT_TASK، fingerprint یک snapshot، ثبت خطا/timeout و عدم تکرار اجرای نامشخص. Bale آرشیو؛ عامل خارجی تا اثبات compliance مجاز نیست.

## B — مأموریت PAPER ONLY
داده معتبر Aster، Hyperliquid، KuCoin و Wallex؛ تشخیص رژیم، کشف/اعتبارسنجی سبد و شبیه‌سازی PAPER با هزینه کامل. معامله واقعی، سفارش، برداشت، انتقال وجه و تغییر مجوز حساب ممنوع.

## C — مراحل T1 تا T8
T1 ممیزی ابزارهای data/research/regime/validation/portfolio/execution/monitoring؛ T2 بررسی پلن/میزبان (خرید پیش‌فرض ممنوع)؛ T3 اتصال عمومی read-only venueها و ثبت freshness/schema/gaps؛ T4 benchmark پژوهش/backtest/regime؛ T5 portfolio/risk و سبد رژیم‌محور؛ T6 PAPER event-driven با fee/spread/slippage/funding/liquidity؛ T7 چرخه PAPER هر venue/market type؛ T8 OOS/holdout و پایش بلندمدت. بدون شواهد مستقل live-readiness ادعا نشود.

## D — دستیار و هزینه
- اولویت: مدیر GitHub کم‌کدنویسی برای PR review، Issue triage و Fix CI؛ ابزار آماده مقدم.
- Groq با توقف در 429/quota؛ Nabeghe از مسیر رایگان؛ Z.ai فقط با انتخاب صریح و هرگز در auto fallback.
- Gemini CLI حذف است؛ مالک کلید API ندارد. Qwen فقط plan/read-only تا قبولی آزمون.
- خرید، اشتراک، کارت، Router، auto-reload و paid fallback ممنوع؛ quota/billing/credential نامعتبر → توقف امن.

## E — Pullfrog و فیکسر
- GitHub App متصل است. اجرای واقعی و review فنی باید با شواهد PR ثبت شود؛ CI سبز یا پیام bot به‌تنهایی کافی نیست.
- Auto provider chain فقط Groq → Nabeghe؛ Z.ai فقط انتخاب دستی. خطای 402/429/quota/billing/credential یعنی توقف، بدون fallback پولی.
- push فقط restricted و روی شاخه کاری؛ shell همیشه disabled. هیچ write مستقیم به main.
- Guard برای PRهای Pullfrog تغییر فایل‌های حاکمیتی/امنیتی/آرشیو/پروژه رسانه را رد می‌کند.
- Fix CI و Issue-to-PR ابتدا در محدوده آزمایشی، با branch-only write، تست حفظ‌شده و PR؛ بدون تغییر secrets/permissions/معاملاتی.
- Auto-merge فقط پس از CI و Guard سبز، بررسی diff و محدودیت فایل‌های محافظت‌شده؛ تغییرات secret، credential، permission، security-sensitive یا معاملاتی هرگز auto-merge نشوند.
- Pullfrog Console فقط با شواهد دسترسی/تنظیمات تأییدشده گزارش شود؛ از روی workflow ادعای تغییر Console نشود.

## F — ایمنی
PAPER ONLY؛ هیچ سفارش واقعی، secret/credential/account/permission change، خرید، پرداخت یا بازنویسی تاریخچه. تغییرات در شاخه و PR؛ ادغام فقط با مجوز صریح مالک و CI موفق. هر اقدام محدود به محدوده ثبت‌شده است.
