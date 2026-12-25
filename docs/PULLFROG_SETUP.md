# راه‌اندازی امن Pullfrog برای Price_bot

## وضعیت
این مخزن Workflow دستی و محافظت‌شده Pullfrog را در شاخه پیش‌فرض دارد. Pullfrog App برای dispatch به ورودی‌های prompt و name نیاز دارد؛ هر دو تعریف شده‌اند. برای حفظ کنترل هزینه، اجرای job فقط وقتی مجاز است که confirmation یا کل prompt دقیقاً برابر RUN_READ_ONLY_TEST باشد.

## مدل هزینه
- Pullfrog برای حساب شخصی و مخازن عمومی رایگان است؛ استفاده از مدل/توکن جدا از پلن Pullfrog محاسبه می‌شود.
- برای این پروژه فقط BYOK با سهمیه رایگانِ تأییدشده یا مدل رایگان مجاز است.
- Pullfrog Router، کارت بانکی، auto-reload، اعتبار پیش‌پرداخت، پلن سازمانی پولی و هر مسیر billing ممنوع است.
- حساب شخصی ممکن است یک allowance مقدماتی مدلِ یک‌باره و محدود به 30 روز داشته باشد؛ آن را با سهمیه دائمی اشتباه نگیرید و برای این پروژه به آن اتکا نکنید.
- مدل انتخابی شاخه مهاجرت: `opencode/deepseek-v4.1-flash-free`؛ OpenCode آن را با قیمت صفر برای ورودی/خروجی و سیاست zero-retention/no-training فهرست کرده است. رایگان‌بودن موقت است و سهمیه/دسترسی تضمین دائمی ندارد. `OPENCODE_API_KEY` برای احراز هویت لازم است؛ ساخت/ذخیره کلید در این PR انجام نمی‌شود.
- ریپوی عمومی/حساب شخصی Pullfrog رایگان است، اما این به معنی رایگان‌بودن همه مدل‌ها نیست؛ Groq Free Plan فقط تا سقف سهمیه رایگان خود رایگان است. برنامه جداگانه Pullfrog for OSS فقط برای پروژه‌های پذیرفته‌شده (در مستندات فعلی: بیش از 1,000 ستاره و پذیرش درخواست) است و نباید فرض شود این ریپو عضو آن است.
- GitHub Actions secret موردنیاز `OPENCODE_API_KEY` فقط از طریق env به اجرای Pullfrog نگاشت می‌شود. مقدار secret هرگز خوانده، چاپ یا در فایل/لاگ درج نمی‌شود. تا زمانی که مالک این secret را در GitHub Actions یا Pullfrog BYOK ذخیره نکند، اجرای مدل با `No provider available` متوقف می‌شود.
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
4. مسیر پیشنهادی رایگان: در حساب OpenCode یک `OPENCODE_API_KEY` بسازید و فقط آن را در GitHub Actions secret با همین نام ذخیره کنید؛ هیچ اعتبار/کارت/auto-reload اضافه نکنید. این کلید صرفاً احراز هویت است؛ Workflow مدل رایگان را صریحاً pin می‌کند و `PULLFROG_MODEL` مانع override مدل توسط Console/Router می‌شود. هرگز کلید را در Issue، PR، prompt، فایل یا log قرار ندهید.
5. پس از ورود Workflow به شاخه پیش‌فرض و Verify manual installation، ابتدا فقط آزمون خواندن پنج سند را اجرا کنید. برای اجرای دستی از GitHub Actions، مقدار confirmation باید دقیقاً `RUN_READ_ONLY_TEST` باشد. از Pullfrog Console فقط prompt دقیقاً برابر RUN_READ_ONLY_TEST ارسال کنید؛ متن دیگری در این فیلد مجاز نیست و مدل همچنان فقط context کنترل‌شده را دریافت می‌کند.
6. نتیجه را با log/artifact واقعی بررسی کنید. تا قبولی آزمون، هیچ PR review خودکار، issue labeling، CI fix، code push یا auto-merge را روشن نکنید.

## Workflow این PR
- فقط `workflow_dispatch` دارد؛ هیچ schedule، pull_request یا issues trigger در خود Workflow تعریف نشده است.
- ورودی‌های اختیاری `prompt` و `name` با schema رسمی Pullfrog تعریف شده‌اند؛ `name` فقط نام اجرای Actions را تعیین می‌کند.
- گیت اجرا: confirmation دقیق `RUN_READ_ONLY_TEST` در GitHub Actions، یا برابر بودن prompt ارسالی از Pullfrog Console با همین عبارت. prompt خام به مدل داده نمی‌شود؛ مدل فقط context فشرده و اعتبارسنجی‌شده را از `scripts/pullfrog_context.py` می‌گیرد.
- بنابراین هر اجرای کنسولی باید prompt دقیقاً برابر `RUN_READ_ONLY_TEST` داشته باشد؛ dispatchهای خودکار که این عبارت را ندارند job را اجرا نمی‌کنند. این گیت تا زمان تأیید هزینه/quota حفظ می‌شود.
- `contents: read` و `id-token: write` فقط برای checkout و احراز هویت OIDC خود Pullfrog است.
- `persist-credentials: false` استفاده شده است.
- Workflow مدل `opencode/deepseek-v4.1-flash-free` را در `model` و `PULLFROG_MODEL` pin می‌کند و `OPENCODE_API_KEY` را فقط به محیط همان step می‌فرستد؛ مقدار secret در مخزن یا prompt قرار نمی‌گیرد. `PULLFROG_MODEL` طبق مستند Pullfrog بر انتخاب Console/Router مقدم است.
- مدل Workflow با `PULLFROG_MODEL` pin شده تا انتخاب Console/Router نتواند مدل پولی را جایگزین کند؛ هیچ Router یا paid fallback مجاز نیست.
- `push: disabled` و `shell: disabled` هم در خود Workflow اعمال شده‌اند و هم باید در Console خاموش بمانند. این دو تنظیم در Workflow محدودیت اضافه ایجاد می‌کنند.
- Prompt به عامل دستور توقف در 429/quota/billing/missing credential/هزینه نامعلوم می‌دهد، اما prompt به‌تنهایی کنترل فنی retry در لایه provider نیست؛ هیچ تضمین قطعی درباره رفتار retry داخلی OpenCode نمی‌دهیم. چون مدل رایگان OpenCode به‌صورت صریح pin شده و Router/fallback پولی تنظیم نشده، هیچ مسیر پرداخت جایگزین نباید فعال شود.
- علاوه بر ورودی‌های Workflow، همین محدودیت‌ها را در Console نیز نگه دارید؛ shell disabled ابزار shell عامل را حذف می‌کند، اما اجرای احتمالی کد setup/dependency یا git را به‌طور مطلق حذف نمی‌کند.

## پس از آزمون اولیه
پس از اثبات اجرای read-only و تأیید رایگان‌بودن مدل، می‌توان جداگانه و مرحله‌ای فقط PR review و issue triage را فعال کرد. هرگونه نوشتن نظر/برچسب باید با حداقل مجوز و آزمون prompt-injection انجام شود. auto-merge و code push همچنان خاموش می‌مانند.


## ساخت context فشرده و گیت پیش از اجرای مدل
- پیش از اجرای Pullfrog، اسکریپت scripts/pullfrog_context.py هر پنج سند اجباری را از checkout جاری به‌طور کامل می‌خواند و با read_required_project_documents در scripts/project_control.py اعتبارسنجی می‌کند؛ تاریخ STATE، کامل‌بودن، تعارض‌های شناخته‌شده و بودجه منبع رعایت می‌شود.
- fingerprint SHA-256 و اندازه هر پنج سند در brief درج می‌شود. هر پنج سند کامل در محیط محلی خوانده و اعتبارسنجی می‌شوند؛ به مدل فقط snippet مأموریت از STATE، کار جاری و اقدام بعدی از CURRENT_TASK، سیاست Pullfrog از docs/PLAN و fingerprintها ارسال می‌شود؛ هیچ سندی truncate نمی‌شود.
- اسکریپت تغییر snapshot در حین خواندن را رد می‌کند و سقف prompt برابر 4,500 کاراکتر است؛ عبور از سقف، heading مفقود/تکراری یا هر سند نامعتبر باعث توقف پیش از اجرای action می‌شود.
- ورودی prompt دستی حذف شده است تا متن آزاد نتواند brief کنترل‌شده را دور بزند. خروجی اسکریپت فقط به ورودی prompt همان step داده می‌شود؛ این مرحله خودش هیچ provider/model call ندارد.
- این تغییر فقط اندازه محتوای تحت کنترل پروژه را محدود می‌کند؛ اندازه کامل درخواست داخلی Pullfrog/مدل تضمین‌شده نیست. بنابراین هیچ ادعایی درباره رفع قطعی TPM مطرح نمی‌شود تا یک آزمون مجاز و موفق با شواهد log وجود داشته باشد.
- اجرای مجدد provider تا بررسی PR/CI، تأیید رایگان‌بودن سهمیه و مجوز صریح جداگانه مالک ممنوع است. در صورت 413/429/quota/billing/هزینه نامعلوم، توقف؛ بدون retry، fallback یا مسیر پولی.
