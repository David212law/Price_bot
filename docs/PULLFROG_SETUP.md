# راه‌اندازی امن Pullfrog برای Price_bot

## وضعیت
این مخزن Workflow دستی و محافظت‌شده Pullfrog را در شاخه پیش‌فرض دارد. Pullfrog App برای dispatch به ورودی‌های prompt و name نیاز دارد؛ هر دو تعریف شده‌اند. برای حفظ کنترل هزینه، اجرای job فقط وقتی مجاز است که confirmation یا کل prompt دقیقاً برابر RUN_READ_ONLY_TEST باشد.

## مدل هزینه
- Pullfrog برای حساب شخصی و مخازن عمومی رایگان است؛ استفاده از مدل/توکن جدا از پلن Pullfrog محاسبه می‌شود.
- برای این پروژه فقط BYOK با سهمیه رایگانِ تأییدشده یا مدل رایگان مجاز است.
- Pullfrog Router، کارت بانکی، auto-reload، اعتبار پیش‌پرداخت، پلن سازمانی پولی و هر مسیر billing ممنوع است.
- حساب شخصی ممکن است یک allowance مقدماتی مدلِ یک‌باره و محدود به 30 روز داشته باشد؛ آن را با سهمیه دائمی اشتباه نگیرید و برای این پروژه به آن اتکا نکنید.
- Groq با `groq/openai/gpt-oss-120b` و `GROQ_API_KEY` همچنان پیش‌فرض است؛ سقف پایه Free مدل 10 RPM، 100 RPD، 8K TPM و 200K TPD است، اما سهمیه باقی‌مانده حساب نامعلوم است.
- شاخه چندارائه‌دهنده، انتخاب دستی `groq`، `nabeghe` و `zai` را اضافه می‌کند. Nabeghe با endpoint `https://nabegheapi.ir/v1` و مدل `nabeghe/free` متصل می‌شود؛ مستند رسمی می‌گوید این گروه فقط از توکن هدیهٔ همان گروه استفاده می‌کند و از کیف‌پول تومانی کم نمی‌کند، اما موجودی هدیهٔ این حساب هنوز معلوم نیست.
- Z.ai با endpoint `https://api.z.ai/api/paas/v4` و مدل `glm-4.7-flash` متصل می‌شود؛ رایگان‌بودن سهمیهٔ این حساب تأیید نشده و تا زمان تأیید نباید انتخاب/اجرا شود.
- نام‌های Secret در workflow: `GROQ_API_KEY`، `NANBEIGE_API_KEY` (نام قدیمی ثبت‌شده در workflow آرشیوی نابغه) و `ZHIPU_API_KEY`. فقط referenceها map شده‌اند؛ هیچ مقدار secret خوانده/چاپ/تغییر داده نشده است.
- ریپوی عمومی/حساب شخصی Pullfrog رایگان است، اما این به معنی رایگان‌بودن همه مدل‌ها نیست؛ Groq Free Plan فقط تا سقف سهمیه رایگان خود رایگان است. برنامه جداگانه Pullfrog for OSS فقط برای پروژه‌های پذیرفته‌شده (در مستندات فعلی: بیش از 1,000 ستاره و پذیرش درخواست) است و نباید فرض شود این ریپو عضو آن است.
- GitHub Actions secret موجود با نام `GROQ_API_KEY` فقط از طریق env به اجرای Pullfrog نگاشت می‌شود. مقدار secret هرگز خوانده، چاپ یا در فایل/لاگ درج نمی‌شود. کلید موجود خوانده یا تغییر داده نمی‌شود.
- اگر مدل رایگان/سهمیه موجود نیست یا وضعیت هزینه نامعلوم است، اجرا نکنید. در BYOK هیچ Router یا fallback پولی پیکربندی نمی‌شود؛ در صورت 429/quota اجرا را متوقف کنید. رفتار retry داخلی provider/agent با prompt قابل تضمین نیست.

## گام‌های نصب که فقط مالک حساب می‌تواند انجام دهد
1. با حساب GitHub مالک وارد کنسول Pullfrog شوید و GitHub App رسمی را فقط برای مخزن `David212law/Price_bot` نصب کنید.
2. در تنظیمات امنیت مخزن:
   - Code pushes = `disabled`
   - Shell = `disabled`
   - Auto-merge = `false`
   - Review approvals = `false`
   - Mention از non-collaborators = `false`
   - تمام automationهای خودکار را در شروع خاموش نگه دارید.
- توجه: shell=disabled ابزار shell عامل را حذف می‌کند، اما به‌تنهایی تضمین نمی‌کند که هیچ کد repository اجرا نشود؛ setup/dependency scripts و git هنوز ممکن است در محیط sandbox اجرا شوند. در آزمون اولیه هیچ hook، dependency install، build یا script سفارشی اضافه نکنید.
3. در Billing فقط BYOK/مدل رایگان را انتخاب کنید؛ Router یا هر تنظیم کارت/پرداخت را فعال نکنید.
4. سه مسیر در workflow با انتخاب دستی در دسترس‌اند: Groq (پیش‌فرض)، Nabeghe و Z.ai. برای Nabeghe فقط `nabeghe/free` انتخاب شود تا به گروه هدیه محدود بماند. Z.ai تا وقتی سهمیه رایگان حساب مستقلاً تأیید نشده انتخاب نشود. نام secretها فقط در workflow map شده‌اند؛ هیچ کلیدی را در Issue، PR، prompt، فایل یا log قرار ندهید.
5. پس از ورود Workflow به شاخه پیش‌فرض و Verify manual installation، ابتدا فقط آزمون خواندن پنج سند را اجرا کنید. برای اجرای دستی از GitHub Actions، مقدار confirmation باید دقیقاً `RUN_READ_ONLY_TEST` باشد. از Pullfrog Console فقط prompt دقیقاً برابر RUN_READ_ONLY_TEST ارسال کنید؛ متن دیگری در این فیلد مجاز نیست و مدل همچنان فقط context کنترل‌شده را دریافت می‌کند.
6. نتیجه را با log/artifact واقعی بررسی کنید. تا قبولی آزمون، هیچ PR review خودکار، issue labeling، CI fix، code push یا auto-merge را روشن نکنید.

## Workflow این PR
- فقط `workflow_dispatch` دارد؛ هیچ schedule، pull_request یا issues trigger در خود Workflow تعریف نشده است.
- ورودی‌های اختیاری `prompt` و `name` با schema رسمی Pullfrog تعریف شده‌اند؛ `name` فقط نام اجرای Actions را تعیین می‌کند.
- گیت اجرا: confirmation دقیق `RUN_READ_ONLY_TEST` در GitHub Actions، یا برابر بودن prompt ارسالی از Pullfrog Console با همین عبارت. prompt خام به مدل داده نمی‌شود؛ مدل فقط context فشرده و اعتبارسنجی‌شده را از `scripts/pullfrog_context.py` می‌گیرد.
- بنابراین هر اجرای کنسولی باید prompt دقیقاً برابر `RUN_READ_ONLY_TEST` داشته باشد؛ dispatchهای خودکار که این عبارت را ندارند job را اجرا نمی‌کنند. این گیت تا زمان تأیید هزینه/quota حفظ می‌شود.
- `contents: read` و `id-token: write` فقط برای checkout و احراز هویت OIDC خود Pullfrog است.
- `persist-credentials: false` استفاده شده است.
- ورودی دستی `provider` بین Groq، Nabeghe و Z.ai انتخاب می‌کند؛ مقدار پیش‌فرض Groq است. Pullfrog برای Nabeghe و Z.ai از named OpenAI-compatible endpoints استفاده می‌کند. secretهای `NANBEIGE_API_KEY` و `ZHIPU_API_KEY` فقط در env همان step map می‌شوند؛ مقدارشان در مخزن یا prompt قرار نمی‌گیرد. اگر مدل در Console override شده، مالک باید آن را Reset کند تا مدل workflow اعمال شود.
- هیچ Router یا paid fallback مجاز نیست.
- `push: disabled` و `shell: disabled` هم در خود Workflow اعمال شده‌اند و هم باید در Console خاموش بمانند. این دو تنظیم در Workflow محدودیت اضافه ایجاد می‌کنند.
- Prompt به عامل دستور توقف در 429/quota/billing/missing credential/هزینه نامعلوم می‌دهد، اما prompt به‌تنهایی کنترل فنی retry در لایه provider نیست؛ هیچ تضمین قطعی درباره رفتار retry داخلی Groq نمی‌دهیم. چون BYOK مستقیم Groq است و Router/fallback پولی تنظیم نشده، هیچ مسیر پرداخت جایگزین نباید فعال شود.
- علاوه بر ورودی‌های Workflow، همین محدودیت‌ها را در Console نیز نگه دارید؛ shell disabled ابزار shell عامل را حذف می‌کند، اما اجرای احتمالی کد setup/dependency یا git را به‌طور مطلق حذف نمی‌کند.

## وضعیت PR #132 و check خودکار (2026-12-25)
- PR #132 با squash در 2026-12-25 به main ادغام شد؛ merge commit=7ebd4d5aecb00883ed2f411b721eaefea8720bb2.
- CI واحدها روی head نهایی PR #132 موفق بود (run=51829465410). Pullfrog auto-check run=51829467905 به علت superseded شدن skipped شد؛ بنابراین اجرای agent/model، inference، token usage یا هزینه از آن check اثبات نشده است.
- Workflow اصلی اکنون انتخاب دستی Groq/Nabeghe/Z.ai را دارد؛ Groq پیش‌فرض است. Secret names فقط map شده‌اند و هیچ مقدار secret خوانده یا تغییر داده نشده است.
- هزینه/مصرف تاریخی Pullfrog و سهمیه جاری هر سه provider نامعلوم است. تا تأیید مستقل سهمیه رایگان و هزینه صفر/درون‌سهمیه، هیچ dispatch یا retry انجام نشود.

## پس از آزمون اولیه
پس از اثبات اجرای read-only و تأیید رایگان‌بودن مدل، می‌توان جداگانه و مرحله‌ای فقط PR review و issue triage را فعال کرد. هرگونه نوشتن نظر/برچسب باید با حداقل مجوز و آزمون prompt-injection انجام شود. auto-merge و code push همچنان خاموش می‌مانند.


## ساخت context فشرده و گیت پیش از اجرای مدل
- پیش از اجرای Pullfrog، اسکریپت scripts/pullfrog_context.py هر پنج سند اجباری را از checkout جاری به‌طور کامل می‌خواند و با read_required_project_documents در scripts/project_control.py اعتبارسنجی می‌کند؛ تاریخ STATE، کامل‌بودن، تعارض‌های شناخته‌شده و بودجه منبع رعایت می‌شود.
- fingerprint SHA-256 و اندازه هر پنج سند در brief درج می‌شود. هر پنج سند کامل در محیط محلی خوانده و اعتبارسنجی می‌شوند؛ به مدل فقط snippet مأموریت از STATE، کار جاری و اقدام بعدی از CURRENT_TASK، سیاست Pullfrog از docs/PLAN و fingerprintها ارسال می‌شود؛ هیچ سندی truncate نمی‌شود.
- اسکریپت تغییر snapshot در حین خواندن را رد می‌کند و سقف prompt برابر 4,500 کاراکتر است؛ عبور از سقف، heading مفقود/تکراری یا هر سند نامعتبر باعث توقف پیش از اجرای action می‌شود.
- ورودی prompt دستی حذف شده است تا متن آزاد نتواند brief کنترل‌شده را دور بزند. خروجی اسکریپت فقط به ورودی prompt همان step داده می‌شود؛ این مرحله خودش هیچ provider/model call ندارد.
- این تغییر فقط اندازه محتوای تحت کنترل پروژه را محدود می‌کند؛ اندازه کامل درخواست داخلی Pullfrog/مدل تضمین‌شده نیست. بنابراین هیچ ادعایی درباره رفع قطعی TPM مطرح نمی‌شود تا یک آزمون مجاز و موفق با شواهد log وجود داشته باشد.
- اجرای مجدد provider تا بررسی PR/CI، تأیید رایگان‌بودن سهمیه و مجوز صریح جداگانه مالک ممنوع است. در صورت 413/429/quota/billing/هزینه نامعلوم، توقف؛ بدون retry، fallback یا مسیر پولی.


## وضعیت نهایی تأییدشده — 2026-12-28 (بر این بخش مقدم بر توضیحات تاریخی بالاست)
- PR #139 با commit `81669d9676575b01539de24b5de1b28ffbc4dd82` و PR #140 با squash commit `391fd578ca72f8eea8c3334893e9fe5963fd5e80` ادغام شدند.
- workflow فعلی `.github/workflows/pullfrog.yml` دارای provider=auto با زنجیره Groq → Nabeghe → Z.ai است؛ انتخاب دستی هر provider نیز وجود دارد. مقدار default در workflow برابر auto است، نه Groq یا Nabeghe.
- Pullfrog run #36 (`52269306033`) برای PR #140 با actor `pullfrog[bot]` و conclusion=success پایان یافت؛ check سبز شد و context builder هر پنج سند را خواند (`PULLFROG_CONTEXT_READY`).
- Groq با HTTP 413 (8,000 TPM limit؛ درخواست 13,530) شکست خورد؛ Nabeghe با مدل `nabeghe/free` موفق شد؛ Z.ai skipped شد. زنجیره Groq→Nabeghe در این اجرا تأیید شد؛ Z.ai هنوز آزموده نشده است.
- PR #140 مستنداتی/rename بود؛ run #36 بازبینی فنی diff کدنویسی را اثبات نمی‌کند. Issue labeling و Fix CI هنوز فعال نشده‌اند.
- مالک رایگان‌بودن Groq، Nabeghe و Z.ai را تأیید کرده است؛ log موجودی سهمیه یا هزینه نهایی حساب را نشان نمی‌دهد. فقط BYOK و سهمیه رایگان؛ هیچ Router، billing، auto-reload یا paid fallback مجاز نیست.
- push و shell همچنان disabled؛ contents:read؛ بدون schedule، approval یا auto-merge. تا اثبات review واقعی و آزمون prompt-injection، Fix CI/Issue Triage را فعال نکنید و Push را restricted نکنید.
- آخرین اقدام بعدی: انتخاب یک PR دارای تغییر کدِ کم‌ریسک برای Review واقعی؛ سپس ارزیابی جداگانه Issue Triage و Fix CI.
