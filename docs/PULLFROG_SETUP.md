# راه‌اندازی امن Pullfrog برای Price_bot

## وضعیت
این مخزن فقط Workflow دستی و محافظت‌شده Pullfrog را در شاخه کاری/PR آماده کرده است. تا نصب GitHub App و فعال‌شدن Workflow در شاخه پیش‌فرض، Pullfrog به مخزن متصل یا عملیاتی نیست.

## مدل هزینه
- Pullfrog برای حساب شخصی و مخازن عمومی رایگان است؛ استفاده از مدل/توکن جدا از پلن Pullfrog محاسبه می‌شود.
- برای این پروژه فقط BYOK با سهمیه رایگانِ تأییدشده یا مدل رایگان مجاز است.
- Pullfrog Router، کارت بانکی، auto-reload، اعتبار پیش‌پرداخت، پلن سازمانی پولی و هر مسیر billing ممنوع است.
- حساب شخصی ممکن است یک allowance مقدماتی مدلِ یک‌باره و محدود به 30 روز داشته باشد؛ آن را با سهمیه دائمی اشتباه نگیرید و برای این پروژه به آن اتکا نکنید.
- اگر مدل رایگان/سهمیه موجود نیست یا وضعیت هزینه نامعلوم است، اجرا نکنید. اتمام quota یا HTTP 429 باید به توقف امن منجر شود.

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
4. اگر از Groq استفاده می‌کنید، تنها مدل مشخصی را انتخاب کنید که حساب Groq واقعاً در سهمیه رایگان ارائه می‌دهد؛ وجود secret به‌تنهایی اثبات رایگان‌بودن مصرف نیست. کلید را فقط در محل امن تنظیمات Pullfrog یا GitHub Actions secret نگه دارید؛ هرگز در Issue، PR، prompt، فایل یا log قرار ندهید.
5. پس از ورود Workflow به شاخه پیش‌فرض و Verify manual installation، ابتدا فقط آزمون خواندن پنج سند را اجرا کنید. مقدار confirmation باید دقیقاً `RUN_READ_ONLY_TEST` باشد.
6. نتیجه را با log/artifact واقعی بررسی کنید. تا قبولی آزمون، هیچ PR review خودکار، issue labeling، CI fix، code push یا auto-merge را روشن نکنید.

## Workflow این PR
- فقط `workflow_dispatch` دارد؛ هیچ schedule، pull_request یا issues trigger ندارد.
- شرط اجرا، confirmation دقیق `RUN_READ_ONLY_TEST` است.
- `contents: read` و `id-token: write` فقط برای checkout و احراز هویت OIDC خود Pullfrog است.
- `persist-credentials: false` استفاده شده است.
- Workflow هیچ provider key یا secret را به محیط نمی‌فرستد؛ مدل باید پس از نصب و بررسی رایگان‌بودن در کنسول تنظیم شود.
- تنظیمات `push=disabled` و `shell=disabled` باید در Console اعمال شوند؛ YAML به‌تنهایی جایگزین آن‌ها نیست. Shell disabled فقط ابزار shell عامل را حذف می‌کند و اجرای احتمالی کد setup/dependency یا git را به‌طور مطلق حذف نمی‌کند.

## پس از آزمون اولیه
پس از اثبات اجرای read-only و تأیید رایگان‌بودن مدل، می‌توان جداگانه و مرحله‌ای فقط PR review و issue triage را فعال کرد. هرگونه نوشتن نظر/برچسب باید با حداقل مجوز و آزمون prompt-injection انجام شود. auto-merge و code push همچنان خاموش می‌مانند.
