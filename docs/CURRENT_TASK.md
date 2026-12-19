# کار جاری Price_bot

## کار جاری
- عنوان: بستن شواهد ضدفراموشی بدون ادعای موفقیت اثبات‌نشده.
- پنج سند مرجع در ابتدای این اقدام مستقیماً از main خوانده شدند؛ گیت پنج‌سندی fail-closed در entrypointهای اصلی پیاده‌سازی شده است.
- Gateway journal/recovery at-most-once و تست‌های ایزوله خطا/بازیابی در CI وجود دارند؛ هیچ state تولیدی برای fault-injection دستکاری نشود.
- Bale E2E-05 و E2E-04 مسیر deterministic_read_only_audit را پوشش دادند؛ مسیر عادی LLM/tool-call همچنان OPEN است.
- E2E-04: run=50327046479، event=workflow_dispatch، conclusion=success؛ Health Monitor PASS؛ Gateway state: update_id=66، message_id=2076، status=completed، offset=67.
- گزارش اصلی E2E-04 اشتباهاً گفت dispatch رخ نداده و در مسیر زمان‌دار ذخیره شد؛ گزارش اصلاح‌شده با مسیر دقیق `reports/control_center/BALE-E2E-20261218-04.md` از طریق PR #93 در main ادغام شد (merge commit `284748541ee5fc3a8a06483437af9dffe59b35e4`).
- Health Monitor در run 50327046479، job 155244638050، PASS و problems=[] بود.
- آخرین schedule event بررسی‌شده: PAPER run=50321669487 در 15:01:33Z success؛ Bale schedule run=50275238284 در 10:22:08Z success. تداوم cadence اثبات نشده است.

## موارد تکمیل‌شده
- گیت پنج‌سندی، اعتبار/بودجه/انقضا و fail-closed برای entrypointهای شناخته‌شده.
- ثبت pre/post action، Gateway journal، atomic state و جلوگیری از replay خودکار درخواست نامشخص.
- regression tests برای تزریق کامل context و fault/recovery ایزوله؛ CIهای قبلی تا 113 تست/7 suite موفق.
- اصلاح مستندات برای تفکیک deterministic audit از مسیر عادی مدل؛ گزارش تصحیح‌شده E2E-04 در main قرار گرفت؛ PR #93 با CI موفق ادغام شد.

## موارد باز
1. مسیر عادی LLM/tool-call Bale و تشخیص Provider واقعی با یک آزمون مجزا؛ Provider در E2E-04 فراخوانی نشد.
2. چند probe مستقل و متوالی Z.ai/Nabeghe؛ اگر ابزار مجاز برای اجرای provider diagnostic در دسترس نبود، NOT VERIFIED بماند.
3. schedule مستقل Bale و Watchdog و تکرار schedule PAPER؛ cadence پایدار هنوز ثابت نشده.
4. آزمون compliance عامل‌های خارجی با receipt/hash/version؛ تا زمان آزمون، OPEN.

## اقدام بعدی
- شواهد PR #93 و فایل گزارش از main read-back شدند؛ 113 تست/7 suite در CI run 50329403195 PASS شد.
- مسیر عادی مدل فقط از ورودی واقعی Bale و با ثبت امن provider/model/error بررسی شود؛ deterministic audit را به‌جای آن قبول نکن.
- برای provider diagnostic یا schedule از dispatch حدسی استفاده نکن؛ فقط مسیر مجاز و شواهد واقعی.
- ادغام خودکار بدون درخواست صریح مالک ممنوع است؛ دستور صریح مالک برای PR/commit مشخص یا batch روشن، مجوز همان ادغام است و تأیید مجدد لازم ندارد. شرط‌ها: گیت پنج‌سندی PASS، بازبینی head/diff، CI و checkهای الزامی PASS، PR باز و mergeable و بدون تعارض، رعایت branch protection/reviews، استفاده از expected_head_sha و read-back از main. اگر شرطی نامعلوم/ناموفق باشد، ادغام متوقف و علت ثبت شود؛ state تولیدی، Secret و مسیر معاملاتی تغییر نکند.
