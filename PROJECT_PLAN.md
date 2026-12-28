# دفتر اهداف و برنامه اجرایی Price_bot

> نسخه اجرایی فشرده. متن کامل برنامه پیشین در docs/history/PROJECT_PLAN_2026-12-28_PRE_RECOVERY.md محفوظ است.
> آخرین بازبینی: 2026-12-28 UTC.

## 1. مأموریت
ساخت سامانه پژوهش و PAPER قابل ممیزی برای Aster، Hyperliquid، KuCoin و Wallex؛ داده معتبر، تشخیص رژیم، کشف و اعتبارسنجی سبد چنداستراتژی و شبیه‌سازی واقع‌گرایانه هزینه/اجرا. سودآوری هدف پژوهشی است، نه تضمین.

## 2. اصول قطعی
- ابزارهای مستقل و آماده مقدم بر کد اختصاصی؛ کدنویسی فقط برای شکاف اثبات‌شده و با مجوز.
- برای هر رژیم چند استراتژی واجد شرایط می‌توان در یک سبد کنترل‌شده داشت؛ فقط سبد رژیم جاری فعال است.
- نبود سبد واجد شرایط یعنی عدم معامله.
- PAPER ONLY؛ هیچ live trading، سفارش واقعی، برداشت، انتقال وجه یا تغییر دسترسی حساب.
- همه نتایج باید قابل بازتولید، دارای timestamp، منبع، فرض و log باشند.

## 3. اهداف و معیارهای پذیرش
1. حاکمیت: هر اقدام با برنامه، مجوز، ریسک و دفتر اقدامات تطبیق داشته باشد.
2. داده: پوشش جداگانه چهار venue و spot/perpetual؛ freshness، schema، gaps، duplicates و outliers ثبت شوند.
3. رژیم: bullish/bearish/ranging با hysteresis/cooldown و کنترل انتقال.
4. سبد: کشف/غربال چنداستراتژی، کنترل correlation/overlap/exposure و انتخاب فقط سبد رژیم جاری.
5. اعتبارسنجی: train/validation/untouched test، walk-forward، ضد leakage/data snooping و اصلاح multiple testing.
6. اجرا: PAPER event-driven با fee، spread، slippage، funding، liquidity، impact، partial fills، rejects و latency.
7. ریسک: محدودیت portfolio-level، drawdown، exposure و توقف امن.
8. گزارش: نتایج جداگانه venue/market/regime با baseline و عدم‌قطعیت.
9. عملکرد: هیچ ادعای سودآوری پایدار یا live-readiness بدون OOS و PAPER طولانی‌مدت مستقل.

## 4. نقشه راه
- T1: ممیزی ابزارهای مستقل برای data/research/regime/validation/portfolio/execution/monitoring.
- T2: بررسی پلن، مجوز و هزینه؛ خرید پیش‌فرض ممنوع.
- T3: اتصال عمومی read-only چهار venue؛ freshness/schema/gaps و cross-check.
- T4: ارزیابی تکرارپذیر ابزارهای research/backtest/regime.
- T5: portfolio/risk و سبد چنداستراتژی رژیم‌محور.
- T6: PAPER event-driven با مدل کامل هزینه.
- T7: چرخه PAPER جداگانه برای هر venue و market type.
- T8: OOS/holdout و پایش بلندمدت؛ بدون شواهد مستقل، live-readiness رد است.

## 5. نقش مدیر و Pullfrog
- اولویت جاری: مدیر GitHub کم‌کدنویسی برای PR review، سپس Issue triage و CI Fixer در ارزیابی‌های مستقل.
- Pullfrog فقط در محدوده read-only review/context؛ Guard باید مسیرهای محافظت‌شده را برای عامل مسدود کند.
- Push در صورت تأیید PR #142 فقط restricted؛ shell همیشه disabled.
- زنجیره auto فقط Groq → Nabeghe؛ Z.ai فقط انتخاب دستی. بدون Router/billing/paid fallback/auto-reload.
- خطای quota، 402/429، credential یا billing یعنی توقف امن. رایگان‌بودن اعلام‌شده، موجودی واقعی سهمیه را ثابت نمی‌کند.
- Hookdeck خارج از محدوده؛ Bale آرشیو و غیرفعال.

## 6. وضعیت مستندشده تا 2026-12-28
- PR #143 بازیابی مستندات با merge commit `c52d3505a596684ce904f20e3b26b10f8e19d578` ادغام شد؛ پنج سند از main بازخوانی و بودجه فایل‌ها PASS شد.
- PR #142 به‌علت عقب‌ماندگی و تغییرات مستنداتی قدیمی superseded شد؛ تغییرات workflow آن در PR #144 از main جدید بازسازی شده‌اند.
- PR #144: Guard برای محافظت از اسناد کنترل/دفتر/تاریخچه؛ Push restricted برای سه provider؛ shell disabled؛ auto فقط Groq→Nabeghe و Z.ai دستی. PR هنوز باید checks را بگذراند و ادغام نشده است.
- Ruleset موقتاً فقط pullfrog را required می‌کند؛ پس از موفقیت checks در PR #144، guard باید دوباره required شود و هر دو check قبل از merge سبز باشند.
- اجرای موفق Pullfrog روی PR #143 ثابت کرد Groq و Nabeghe موفق شدند و Z.ai skipped شد؛ این نتیجه هزینه صفر یا quota باقیمانده را ثابت نمی‌کند.
- بازبینی واقعی PR دارای تغییر کد، Issue Triage و CI Fixer هنوز باز هستند.

## 7. وابستگی‌ها و توقف امن
- ابزار آماده/میزبانی‌شده و قابل استفاده از Android در اولویت است؛ هیچ نصب، خرید یا اتصال حساب بدون مجوز جداگانه.
- داده عمومی/read-only مقدم است؛ هیچ API key حساب صرافی لازم یا مجاز نیست.
- کمبود مدرک، هزینه نامعلوم، داده stale، quota نامعلوم یا مجوز مبهم یعنی OPEN/STOPPED، نه PASS.

## 8. تغییر برنامه
هر تغییر هدف/ترتیب/معیار باید با تصمیم مالک، دلیل، ریسک و ledger ثبت شود. این نسخه خلاصه اجرایی است؛ متن کامل تاریخی در docs/history/PROJECT_PLAN_2026-12-28_PRE_RECOVERY.md محفوظ است.
