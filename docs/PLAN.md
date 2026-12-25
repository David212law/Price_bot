# برنامه تفصیلی Price_bot

## مرجع و اولویت
تصمیم جدید مالک در PROJECT_CONTROL.md و PROJECT_PLAN.md مقدم است. وضعیت از docs/STATE.md و کار جاری از docs/CURRENT_TASK.md خوانده شود؛ حافظه گفتگو مرجع نیست.

## A — ضدفراموشی
### A1. منبع حقیقت
پنج سند از یک شاخه/snapshot خوانده شوند. STATE حداکثر 50 خط؛ CURRENT_TASK دقیقاً یک کار و یک اقدام بعدی؛ fingerprintها از همان snapshot.

### A2. مطالعه اجباری
- پیش از اقدام عملیاتی، هر پنج سند کامل خوانده و گیت `scripts/project_control.py` اجرا شود.
- کنترل کامل‌بودن، تاریخ، بودجه، تعارض، مجوز و CURRENT_TASK؛ بدون truncate یا حدس.
- سند مفقود/خالی/ناخوانا/متناقض/بیش‌ازبودجه یا مجوز نامشخص → fail-closed برای اقدام متأثر و ثبت blocker.
- انقضای STATE با مجوز صریح مالک فقط از مسیر A5 بازیابی می‌شود؛ تا پایان آن workflow اجرایی، provider call و PAPER ممنوع.
- بودجه prompt: هدف 18,000 و سقف 20,000؛ STATE/PLAN/CURRENT_TASK حداکثر 4,000/4,500/5,500 کاراکتر.

### A3. دفتر و snapshot
پیش/پس هر اقدام مهم در action_ledger ثبت شود: هدف، علت، محدوده، مجوز، ریسک، نتیجه، شواهد، commit و پنج fingerprint. خطا/توقف نیز ثبت شود. تغییر snapshot → توقف امن.

### A4. معیار پذیرش
1. پنج سند و fingerprint پیش از اقدام.
2. سند نامعتبر یا مجوز نامشخص → توقف؛ انقضای STATE فقط از A5.
3. CURRENT_TASK خالی، placeholder یا heading تکراری رد شود.
4. ref/commit و fingerprintها از یک snapshot.
5. شکست/timeout/interrupted در ledger؛ اجرای نامشخص تکرار نشود.
6. Bale آرشیو بماند؛ عامل خارجی تا اثبات بارگذاری اسناد compliant نیست.

### A5. بازیابی STATE منقضی با مجوز مالک
1. دستور صریح مالک، مجوز محدود بازیابی مستند است؛ تأیید تکراری لازم نیست.
2. ledger پیشینی، شاخه مستقل و بازخوانی پنج سند از همان snapshot.
3. تعارض‌ها رفع و متن قدیمی/فعال تفکیک؛ STATE/CURRENT_TASK با تاریخ، اعتبار، وضعیت و اقدام بعدی اصلاح.
4. STATE حداکثر 50 خط؛ read-back، fingerprint نهایی و ledger پسینی.
5. تا پایان بازیابی فقط مستندسازی و CI غیرعملیاتی؛ provider، workflow اجرایی و PAPER ممنوع.

## B — مأموریت PAPER ONLY
داده معتبر Aster، Hyperliquid، KuCoin و Wallex؛ تشخیص رژیم؛ کشف/اعتبارسنجی سبد چنداستراتژی؛ شبیه‌سازی PAPER با هزینه کامل. معامله واقعی، سفارش، برداشت، انتقال وجه و تغییر مجوز حساب ممنوع.

## C — مراحل T1 تا T8
- T1: ممیزی ابزارهای مستقل data/research/regime/validation/portfolio/execution/monitoring.
- T2: بررسی مجوز/پلن/میزبان؛ خرید پیش‌فرض ممنوع.
- T3: اتصال عمومی read-only venueها؛ ثبت freshness/schema/gaps.
- T4: ارزیابی ابزار research/backtest/regime با خروجی تکرارپذیر.
- T5: portfolio/risk و سبد متنوع رژیم‌محور.
- T6: PAPER event-driven با fee/spread/slippage/funding/liquidity.
- T7: چرخه PAPER برای هر venue/market type.
- T8: OOS/holdout و پایش بلندمدت؛ بدون شواهد مستقل، live-readiness ادعا نشود.

## D — دستیار و هزینه
- اولویت مالک: مدیر GitHub کم‌کدنویسی برای PR review، Issue triage و گزارش؛ ابزار آماده مقدم.
- Groq: سهمیه رایگان، توقف در 429/quota؛ بدون billing. PR #114 با schedule/write permissions فعلی امن نیست.
- Qwen Code: plan/read-only تا قبولی آزمون؛ آزمایش fixture با NaN شکست خورد و Qwen تأیید نشده.
- Gemini CLI حذف است؛ مالک اعلام کرده کلید API ندارد.
- خرید، اشتراک، کارت، Router، auto-reload و پرداخت خودکار ممنوع؛ quota نامعلوم/تمام = توقف.

## E — Pullfrog
- راهنما: docs/PULLFROG_SETUP.md؛ Workflow دستی در .github/workflows/pullfrog.yml.
- GitHub App/OAuth فقط توسط مالک؛ بدون نصب، Pullfrog غیرفعال است.
- ابتدا فقط workflow_dispatch با confirmation دقیق RUN_READ_ONLY_TEST؛ بدون schedule/event trigger.
- Console: push=disabled، shell=disabled، auto-merge=false، approval=false؛ سایر automationها خاموش.
- فقط مدل رایگان یا BYOK با سهمیه رایگان تأییدشده؛ توکن مدل جدا از پلن است؛ Router/card ممنوع.
- شاخه feat/pullfrog-multi-provider-20261225 مسیر انتخاب دستی Groq/Nabeghe/Z.ai را آماده می‌کند؛ Groq پیش‌فرض است. Nabeghe فقط با مدل nabeghe/free (توکن هدیه) مجاز؛ Z.ai تا تأیید سهمیه رایگان غیرفعال برای اجرا بماند. هیچ provider call/dispatch بدون تأیید هزینه.
- PR #132 CI واحدها را پاس کرده (run=51828892507)؛ check خودکار Pullfrog به علت superseded شدن skipped شد (run=51828896029، job=160232865085). این رویداد اجرای مدل یا مصرف/هزینه را اثبات نمی‌کند؛ هیچ retry/dispatch تا تأیید سهمیه و هزینه مجاز نیست.
- آزمون اول فقط خواندن پنج سند؛ سپس PR review و Issue triage مرحله‌ای؛ push/auto-merge خاموش.

## F — ایمنی
هیچ مرحله‌ای مجوز معامله واقعی، secret/credential/account/permission change، خرید یا merge به main نمی‌دهد. تغییرات در شاخه و PR؛ merge فقط با مجوز صریح مالک و CI موفق. CI سبز به‌تنهایی اثبات عملکرد کامل نیست.
