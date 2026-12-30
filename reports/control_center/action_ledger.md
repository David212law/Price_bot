# دفتر پایدار اقدامات مرکز فرماندهی

> این فایل دفتر append-only است و از پنج سند اجباری مطالعه جدا نگه داشته می‌شود. سوابق تاریخی منتقل‌شده حذف نشده‌اند.

### ACT-20261217-007 — همگام‌سازی اسناد پس از ادغام PR #48
- زمان: 2026-12-16 UTC
- هدف: ثبت نتیجه ادغام PR #48 در دفتر کنترل و تعیین کار جاری معتبر.
- علت: PR #48 پس از CI موفق و تأیید جداگانه مالک با روش squash در main ادغام شد.
- محدوده: فقط PROJECT_CONTROL.md، docs/STATE.md و docs/CURRENT_TASK.md در شاخه مستنداتی؛ PR و CI و read-back. PROJECT_PLAN.md و docs/PLAN.md بدون تغییر.
- مجوز: تأیید صریح مالک در 2026-12-16 UTC برای همگام‌سازی پس از PR #48؛ ادغام PR جدید نیازمند تأیید جداگانه است.
- پنج سند مرجع پیش از اقدام از main خوانده شدند:
  - PROJECT_CONTROL.md: `7fef6ed5e53fdc60dbf55cf6ed1199a98115c0a4`
  - PROJECT_PLAN.md: `1ea5618b4e7a77ae1c4dab7f50a3daf752c9ce18`
  - docs/STATE.md: `b254168cd7717f45b9798ef81eeda076406b3467`
  - docs/PLAN.md: `a612bd9ba4abac645d687199f2ef2294cc3428d5`
  - docs/CURRENT_TASK.md: `f7b8f3a8789aaa1f65ef6ae46787417503074749`
- مبنای شاخه: main برابر `5507a8ddea14e2b9d7361d5dc59d0c7aec4b509d`.
- شواهد PR #48: CI run `49905236319` روی head `df1a6674454c9f8c19eea3651c865ee77c585835` موفق؛ squash merge `5507a8ddea14e2b9d7361d5dc59d0c7aec4b509d`؛ پنج سند پس از ادغام بازخوانی شدند.
- ریسک/اثر: فقط مستندات؛ هیچ کد، Workflow، Gateway، Secret، credential، حساب یا فایل عملیاتی تغییر نمی‌کند؛ هیچ پیام Bale، dispatch، PAPER، سفارش یا عملیات صرافی اجرا نمی‌شود.
- وضعیت پیش از اقدام: APPROVED; DOCS/PR/CI ONLY; NO MERGE; NO LIVE BALE; NO PAPER/ORDER/EXCHANGE ACTION.
- نتیجه تکمیلی: CI run `49905785006` روی head `af6eb224b4257c1d204b72d28319c279b0d01975` شکست خورد؛ دو خطای بودجه و یک assertion ناشی از ثبت تست در PROJECT_CONTROL.md.
- وضعیت نهایی: FAILED_WITH_EVIDENCE; PR #49 باز و ادغام‌نشده.

#### تکمیل ACT-20261217-007
- CI: run `49905785006` ناموفق؛ job `153805069760`؛ علت مستقیم، append شدن لاگ تست به سند مرجع و عبور از سقف 200,000 کاراکتر بود.
- اقدام بعدی: PR #49 با اصلاح جداسازی دفتر اقدامات تکمیل می‌شود؛ هیچ عملیات زنده انجام نشد.

### ACT-20261217-008 — جداسازی دفتر اقدامات
- زمان/مجوز: 2026-12-16 UTC؛ تأیید مالک برای راه‌حل حداقلی؛ فقط شاخه/PR/CI، بدون merge.
- علت: CI run `49905785006`؛ تست تشخیصی به‌طور پیش‌فرض در PROJECT_CONTROL.md ثبت می‌کرد و از سقف 200,000 کاراکتر عبور می‌شد.
- محدوده: scripts/project_control.py، tests/test_project_control.py، .github/workflows/bale_chat.yml، reports/control_center/action_ledger.md و اسناد.
- پنج سند مبنا: PC `8a9dbaf8ef9c2da6146e921bbecee2b100ceb5d5`; PP `1ea5618b4e7a77ae1c4dab7f50a3daf752c9ce18`; STATE `ef130486921048ab409709fb4a0025a7be1cc1dc`; PLAN `a612bd9ba4abac645d687199f2ef2294cc3428d5`; TASK `3e8517c321d601a26c3c31831ba616a56756c457`.
- ایمنی: فقط مقصد ثبت سوابق و فهرست فایل commit در Workflow موجود؛ بدون dispatch، پیام Bale، PAPER، سفارش یا عملیات صرافی.
- وضعیت پیش از اقدام: APPROVED; BRANCH/PR/CI ONLY; NO MERGE.


#### تکمیل ACT-20261217-008
- نتیجه: مقصد پیش‌فرض ثبت پیش/پس از اقدام از PROJECT_CONTROL.md به reports/control_center/action_ledger.md جدا شد؛ پوشه در صورت نیاز ساخته می‌شود؛ سازگاری مسیر سفارشی صریح حفظ شد.
- پایداری: مرحله commit موجود در bale_chat.yml اکنون ledger جداگانه را نیز ثبت می‌کند؛ هیچ poll/routing/message/secret یا زمان‌بندی تغییر نکرد.
- تست: CI run `49907128181`، job `153809911852`، head `f7bc70b027d20501b453ed8ee1da7de6ebb24fc5`؛ نتیجه success؛ 71 تست (10+30+14+8+3+6) و هر دو compile step موفق.
- read-back: پنج سند غیرخالی؛ حجم کل 197,462 کاراکتر؛ STATE برابر 50 خط.
- وضعیت نهایی: PASSED_WITH_EVIDENCE; PR #49 باز و ادغام‌نشده؛ ادغام فقط با تأیید جداگانه مالک. هیچ پیام Bale، dispatch عملیاتی، PAPER، سفارش یا عملیات صرافی انجام نشد.

### ACT-20261216T232808Z-54D9CB — پیش از اقدام
- زمان UTC: 20261216T232808Z
- عامل: central_manager
- اقدام: provider_model_request
- هدف/علت: تحلیل درخواست و تصمیم‌گیری برای انتخاب ابزار مجاز.
- مجوز: درخواست مالک؛ بدون تغییر مخزن مگر ابزار مجاز و مجوز صریح
- محدوده: ارائه‌دهنده مدل و prompt کنترل‌شده
- ریسک/اثر: اثر محدود به عملیات ثبت‌شده؛ جزئیات باید در نتیجه درج شود.
- وضعیت: RUNNING

#### تکمیل ACT-20261216T232808Z-54D9CB
- زمان UTC: 2026-12-16T23:28:10Z
- وضعیت نهایی: PASSED_WITH_EVIDENCE
- نتیجه: پاسخ مدل دریافت شد؛ تصمیم و ابزارهای بعدی در گزارش ثبت می‌شوند.
- مدرک: گزارش مرکز فرماندهی

### ACT-20261216T232810Z-55B5AF — پیش از اقدام
- زمان UTC: 20261216T232810Z
- عامل: central_manager
- اقدام: save_manager_report
- هدف/علت: ذخیره گزارش نهایی تحلیل مدل و ابزارها؛ ثبت پیشینی برای قابلیت ممیزی.
- مجوز: درخواست مالک؛ فقط گزارش داخلی، بدون تغییر مسیر معاملاتی
- محدوده: reports/control_center
- ریسک/اثر: اثر محدود به عملیات ثبت‌شده؛ جزئیات باید در نتیجه درج شود.
- وضعیت: RUNNING

#### تکمیل ACT-20261216T232810Z-55B5AF
- زمان UTC: 2026-12-16T23:28:10Z
- وضعیت نهایی: PASSED_WITH_EVIDENCE
- نتیجه: گزارش نهایی ذخیره شد.
- مدرک: reports/control_center/20261216T232810Z_price_bot.md


### ACT-20261218-001 — اصلاح گیت سلامت و آزمون تشخیصی Groq
- تاریخ ثبت محلی: 2026-12-18؛ تاریخ مبنای UTC در CI: 2026-12-17
- هدف: رفع FAIL کاذب Health Monitor پس از اضافه‌شدن Workflow تشخیصی Groq و کوتاه‌کردن مسیر تشخیص 403.
- علت: allowlist در `scripts/health_monitor.py` فقط سه Workflow را مجاز می‌دانست؛ PR #51 یک Workflow دستی چهارم اضافه کرد.
- محدوده مجاز: `scripts/health_monitor.py`، `tests/test_health_monitor.py`، `.github/workflows/groq_no_tools_check.yml`، اسناد وضعیت/کنترل و این دفتر؛ شاخه و PR בלבד.
- مجوز: موافقت صریح مالک در این گفتگو با رفع مانع Health Monitor و ادامه آزمایش محدود Groq؛ اجرای Workflow همچنان نیازمند تأیید جداگانه است.
- پنج سند مرجع از main پیش از اقدام خوانده شدند؛ SHAها در گزارش اجرای ابزار ثبت شدند.
- ریسک/اثر: تغییر allowlist و تست آن؛ افزودن User-Agent توصیفی؛ اجرای درخواست بزرگ فقط پس از موفقیت درخواست کوچک. هیچ Secret یا تنظیم تولیدی تغییر نمی‌کند.
- وضعیت پیش از اقدام: APPROVED; BRANCH/PR/CI ONLY; NO WORKFLOW DISPATCH; NO BALE/PAPER/ORDER/EXCHANGE.
- وضعیت: RUNNING.


#### به‌روزرسانی ACT-20261218-001 — اصلاح تاریخ مبنای UTC
- علت: CI run `50166283719` در 2026-12-17 UTC اجرا شد و سه تست به‌علت تاریخ آینده STATE شکست خوردند؛ تاریخ 2026-12-18 محلی به‌اشتباه به‌عنوان UTC ثبت شده بود.
- اصلاح: تاریخ STATE به 2026-12-17 UTC تغییر کرد؛ CURRENT_TASK نیز مانع و اقدام بعدی را ثبت می‌کند.
- وضعیت: اصلاح در شاخه PR؛ CI مجدد و read-back در انتظار.


#### تکمیل اصلاح ACT-20261218-001 — نشانگر ایمنی STATE
- علت: بازبینی fail-closed validator نشان داد عبارت دقیق «فقط سبد رژیم جاری فعال باشد» باید در STATE وجود داشته باشد؛ نسخه قبلی فقط مفهوم مشابه داشت.
- اصلاح: عبارت دقیق الزامی به STATE اضافه شد؛ هیچ منطق اجرایی تغییر نکرد.
- وضعیت: در انتظار نتیجه CI جدید.


#### تکمیل اصلاح ACT-20261218-001 — آزمون inventory دقیق
- علت: تغییرات قبلی فقط docs بودند و به‌علت path filter اجرای CI جدید را فعال نمی‌کردند؛ برای راستی‌آزمایی اصلاح allowlist، یک regression test معنادار برای inventory دقیق چهار Workflow فعال افزوده شد.
- تغییر: تست `test_expected_workflow_inventory_is_exactly_four_active_workflows` در `tests/test_health_monitor.py`.
- وضعیت: CI جدید باید روی commit حاوی تست اجرا شود.

#### تکمیل ACT-20261218-001 — PR #52 ادغام و read-back

- نتیجه: PR #52 با squash ادغام شد؛ merge commit `2e58741f7eb985420e0e14b8b78da779af7e39c2`.
- CI: run `50167049729`، head `602c57e7c7f142b821412222d18624fe9026db86`، نتیجه success؛ compile modules، compile research engine و unit tests همگی موفق.
- Read-back main: `scripts/health_monitor.py` blob `0904000e98ad43e0933bfc4ada1b241779540280`; `tests/test_health_monitor.py` blob `a2059e4ddb58185ec1dc515f1313bf72032c803c`; Groq workflow blob `bec78214cff8ce7e8b5bc9b26e446a914118bfbe`.
- Read-back اسناد: STATE `3ff1022afb830ec2a88b372f318666c666e98d77`; CURRENT_TASK `90f3770338717009894d1374c4107e6b16fb5fed`; ledger `d3524b34d2171f86839181d7ef15df9677fa7ad6`.
- PR #50 قدیمی و غیرقابل‌ادغام بود و پس از ادغام PR #52 بسته شد؛ هیچ محتوایی از PR #50 ادغام نشد.
- وضعیت نهایی: MERGED_AND_CI_PASSED; هیچ Groq dispatch، پیام Bale، PAPER، سفارش یا عملیات صرافی انجام نشد.

### ACT-20261218-002 — همگام‌سازی اسناد پس از PR #52

- هدف: ثبت نتیجه واقعی ادغام PR #52، CI و پاک‌سازی PR #50 در اسناد جاری.
- علت: ACT-20261218-001 در main باید از RUNNING به نتیجه نهایی دارای مدرک منتقل شود.
- محدوده: فقط docs/STATE.md، docs/CURRENT_TASK.md و این دفتر در شاخه مستنداتی؛ PR و read-back.
- مجوز: دستور جاری مالک برای تکمیل کارهای پروژه و به‌روزرسانی مستمر دفترها؛ بدون گسترش به معاملات یا تغییرات عملیاتی خارج از محدوده.
- پنج سند مرجع از main پیش از اقدام خوانده شدند: PROJECT_CONTROL.md `d570c67d7da2edc19a53facae068ea4c1cc95277`; PROJECT_PLAN.md `1ea5618b4e7a77ae1c4dab7f50a3daf752c9ce18`; STATE `3ff1022afb830ec2a88b372f318666c666e98d77`; PLAN `a612bd9ba4abac645d687199f2ef2294cc3428d5`; CURRENT_TASK `90f3770338717009894d1374c4107e6b16fb5fed`.
- شواهد: PR #52 merge `2e58741f7eb985420e0e14b8b78da779af7e39c2`; CI run `50167049729` موفق؛ PR #50 بسته شد و merge نشد.
- ریسک/اثر: فقط مستندات و دفتر در شاخه؛ بدون تغییر کد/Workflow/Gateway/Secret و بدون dispatch، پیام Bale، PAPER یا سفارش.
- وضعیت پیش از اقدام: APPROVED; DOCS/PR/CI ONLY; NO GROQ DISPATCH; NO BALE/PAPER/ORDER/EXCHANGE.
- وضعیت: RUNNING.


#### تکمیل ACT-20261218-002 — PR #53 ادغام شد
- نتیجه: PR #53 با squash ادغام شد؛ merge commit `0d2ce95ada39f6ede6e18211d8762f4749370c7d`.
- Read-back main: STATE blob `6d86d877f544284847c416f80b52e0ef097696e9` (38 خط)؛ CURRENT_TASK blob `147bc5b78acfd948ae75b48fd8c1b7ed886bac08`؛ ledger پیش از این ثبت blob `1dfbf0f93307c8d3429d158fcb45fa8ff3519e20`.
- نتیجه: STATE و CURRENT_TASK اکنون PR #52، CI موفق و کار بعدی را نشان می‌دهند؛ اقدام ACT-20261218-002 تکمیل شد.
- وضعیت نهایی: PASSED_WITH_EVIDENCE; PR #53 merged; فقط مستندات/دفتر تغییر کرد.


### ACT-20261218-003 — اصلاح مسیر import عامل گزارش‌دهی بله
- زمان UTC: 2026-12-17/18؛ ثبت بر مبنای اجرای واقعی GitHub Actions و بازبینی main.
- هدف/علت: رفع خطای قطعی `ModuleNotFoundError: No module named 'scripts'` در اجرای مستقیم `scripts/trade_reporting_agent.py` از Workflow بله.
- محدوده: فقط `scripts/trade_reporting_agent.py`، تست موجود `tests/test_trade_reporting_agent.py`، اسناد وضعیت و این دفتر؛ شاخه/PR/CI. بدون تغییر `bale_chat.yml`، `bale_gateway.py`، secrets، tokenها، تنظیمات صرافی یا مسیر PAPER.
- مجوز: دستور صریح مالک در گفتگو برای حل مستقل مشکلات ایجنت بله؛ اصلاح محدود به علت اثبات‌شده و آزمون regression.
- پنج سند مرجع main پیش از اقدام خوانده شدند: PROJECT_CONTROL.md `d570c67d7da2edc19a53facae068ea4c1cc95277`; PROJECT_PLAN.md `1ea5618b4e7a77ae1c4dab7f50a3daf752c9ce18`; STATE `6d86d877f544284847c416f80b52e0ef097696e9`; PLAN `a612bd9ba4abac645d687199f2ef2294cc3428d5`; CURRENT_TASK `147bc5b78acfd948ae75b48fd8c1b7ed886bac08`.
- شواهد مبنا: Bale schedule run `50154115960`، job `154659301972`؛ daily digest شکست خورد و log خطای import را نشان داد. Health Monitor failure همان run مربوط به revision قبل از PR #52 بود؛ نسخه فعلی main شامل allowlist چهار workflow و تست آن است.
- ریسک/اثر: import bootstrap محدود و برگشت‌پذیر؛ آزمون فقط اجرای `--help` بدون شبکه، Bale API یا نوشتن state.
- وضعیت پیش از اقدام: APPROVED; BRANCH/PR/CI ONLY; NO BALE MESSAGE; NO WORKFLOW DISPATCH; NO PAPER/ORDER/EXCHANGE.
- وضعیت: RUNNING.


#### تکمیل ACT-20261218-003 — کشف مانع واقعی گیت پنج‌سندی
- CI نخست PR #55 در run `50169523117` شکست خورد؛ پس از هم‌راستا کردن fixtureها، run `50169650894` سه تست deterministic را همچنان با `Required project document is incomplete: docs/STATE.md (هیچ معامله واقعی مجاز نیست)` شکست داد.
- علت ریشه‌ای: متن واقعی `docs/STATE.md` در main عبارت دقیق موردنیاز validator را نداشت؛ بنابراین گیت مرکزی می‌توانست پیش از فراخوانی Groq یا ابزارها درخواست را متوقف کند. این مانع از خطای import مستقل است.
- اصلاح: عبارت دقیق «هیچ معامله واقعی مجاز نیست؛ فقط PAPER.» به مأموریت STATE افزوده شد؛ بدون تغییر قواعد معامله یا مسیر اجرا. تست‌های fixture نیز با نشانگرهای فعلی گیت هم‌راستا شدند.
- اعتبارسنجی: CI روی head جدید باید دوباره اجرا شود؛ تا موفقیت آن، ادغام انجام نمی‌شود.

#### تکمیل ACT-20261218-003 — PR #55 ادغام و CI موفق
- نتیجه: PR #55 با squash ادغام شد؛ merge commit ce69ffe27f6053b4083ac014e47142bb4be4aff8.
- تغییرات read-back شده در main: scripts/trade_reporting_agent.py blob 2edf858f92ce77954acadb5a39a6c9a8f4d268c2؛ tests/test_trade_reporting_agent.py blob b57b88ca5bf12c39d193000314127c39952383ce؛ tests/test_control_center_orchestration.py blob 4fcbf0a406bcb7365bb4f3768d2044c86396e6b5؛ docs/STATE.md blob 95d4e387d39f69f5afd0e68529e1108b171166e7.
- CI نهایی: run 50169791293، job 154714457996، head آزموده‌شده bda95ab4e87301e013c713e85f37ea60d8abb7b9، نتیجه success؛ شش suite و 74 تست موفق. آخرین commit شاخه PR پس از آن فقط تکمیل ledger بود.
- دو شکست CI پیشین در runهای 50169523117 و 50169650894 ثبت و تحلیل شدند؛ fixtureهای قدیمی هم‌راستا و نشانگر مفقود STATE اصلاح شد.
- نتیجه محدود: خطای import عامل گزارش‌دهی و توقف گیت پنج‌سندی رفع شده‌اند؛ این هنوز اثبات اجرای end-to-end پیام واقعی Bale یا سازگاری زنده Groq نیست.
- بدون تغییر Gateway، poller، Workflow بله، secrets، تنظیمات صرافی، PAPER یا سفارش. مرحله بعد فقط مشاهده run زمان‌بندی‌شده و سپس آزمون کنترل‌شده Groq/فرمان است.
- وضعیت نهایی ACT-20261218-003: PASSED_WITH_EVIDENCE برای اصلاح کد/اسناد و CI؛ BALE_LIVE_COMMAND_VERIFICATION: OPEN.

### ACT-20261218-004 — fallback برای خطای ناسازگاری tool_choice در Groq
- هدف/علت: خطای گزارش‌شده Groq با HTTP 400 و hint=tool_choice_conflict در تشخیص فعلی شناخته می‌شود، اما تابع fallback آن را واجد شرایط fallback نمی‌داند؛ در نتیجه Nabeghe و Z.ai اصلاً امتحان نمی‌شوند.
- محدوده: فقط scripts/control_center.py، tests/test_control_center_orchestration.py و این دفتر؛ شاخه/PR/CI. بدون تغییر Bale Gateway، Bale workflow، secrets، ابزارها، مدل پیش‌فرض یا مسیر PAPER.
- مجوز: دستور صریح مالک برای حل مستقل مشکلات ایجنت بله؛ اصلاح محدود به خطای شناخته‌شده و آزمون‌های mock، بدون فراخوانی زنده API.
- پنج سند مرجع main پیش از اقدام خوانده شدند: PROJECT_CONTROL.md d570c67d7da2edc19a53facae068ea4c1cc95277؛ PROJECT_PLAN.md 1ea5618b4e7a77ae1c4dab7f50a3daf752c9ce18؛ STATE e96c3dfe070f868e00cea5884a3ecae2fbf2cc21؛ PLAN a612bd9ba4abac645d687199f2ef2294cc3428d5؛ CURRENT_TASK 1943d95a7a92427cf03a828f37db8fd64cec06d8.
- ریسک/اثر: فقط تصمیم fallback در خطای مشخص‌شده تغییر می‌کند؛ کلیدهای fallback فقط از env موجود خوانده می‌شوند و هرگز چاپ نمی‌شوند. تست‌ها از provider mock استفاده می‌کنند و هیچ API واقعی فراخوانی نمی‌شود.
- وضعیت پیش از اقدام: APPROVED; BRANCH/PR/CI ONLY; NO LIVE PROVIDER CALL; NO BALE MESSAGE; NO WORKFLOW DISPATCH; NO PAPER/ORDER/EXCHANGE.
- وضعیت: RUNNING.
#### تکمیل ACT-20261218-004 — PR #57 ادغام و CI موفق
- نتیجه: PR #57 با squash ادغام شد؛ merge commit 5e062f80bb8be2355239441e8862f5d1b76de04b.
- تغییرات read-back شده در main: scripts/control_center.py blob 55696cbf16542b3e7e0f746079514466dc5f1f42؛ tests/test_control_center_orchestration.py blob 8419e732f4e93a4e5d28321af30b72779edb2132.
- CI نهایی: run 50170438920، job 154716730400، head آزموده‌شده ee5e7defda43b5473de0238dae0b008394237daf، نتیجه success؛ شش suite و 76 تست موفق.
- دو regression test جدید ثابت کردند HTTP 400 با hint=tool_choice_conflict به‌ترتیب Nabeghe و در نبود آن Z.ai را امتحان می‌کند؛ خطای authentication همچنان fallback نمی‌شود.
- هیچ درخواست زنده به Groq/Nabeghe/Z.ai، پیام Bale، dispatch، PAPER یا سفارش انجام نشد. سازگاری واقعی provider و اجرای واقعی فرمان Bale همچنان OPEN است.
- وضعیت نهایی ACT-20261218-004: PASSED_WITH_EVIDENCE برای منطق fallback و CI؛ LIVE_PROVIDER_VERIFICATION: OPEN.
### ACT-20261218-005 — اجرای مجدد کنترل‌شده چرخه Bale برای راستی‌آزمایی اصلاحات
- هدف/علت: بررسی واقعی Health Monitor، poller و عامل گزارش‌دهی پس از ادغام PR #55 و #57؛ cron جدید پس از ادغام هنوز run قابل مشاهده‌ای روی main جدید ارائه نکرده است.
- محدوده: اجرای مجدد job تاریخی Bale schedule run 50154115960، job 154659301972؛ workflow در checkout صریحاً main را می‌خواند، بنابراین کد جاری PR #55/#57 اجرا خواهد شد.
- اثر مورد انتظار: Health Monitor، poll کردن updateهای بله، پردازش پیام‌های صف‌شده مالک و اجرای daily digest؛ ممکن است پیام پاسخ/گزارش ارسال و offset/reporting state به‌روزرسانی و commit شود.
- مجوز: درخواست صریح مالک برای اجرای مستقل ایجنت بله و رفع مشکل آن؛ این اقدام فقط rerun همان job موجود است، نه dispatch PAPER جداگانه.
- پنج سند مرجع main پیش از اقدام خوانده شدند: PROJECT_CONTROL.md d570c67d7da2edc19a53facae068ea4c1cc95277؛ PROJECT_PLAN.md 1ea5618b4e7a77ae1c4dab7f50a3daf752c9ce18؛ STATE 51f69ececb3822c39c26c9883435ebaafeb355a2؛ PLAN a612bd9ba4abac645d687199f2ef2294cc3428d5؛ CURRENT_TASK d31a0859ee12c0e4b461e32acfb7d07b014fdce7.
- ریسک/اثر: اجرای job ممکن است پیام‌های در صف را پردازش کند و پیام Bale/state commit کند؛ Gateway و workflow در این اقدام تغییر نمی‌کنند. هیچ secret خوانده یا چاپ نمی‌شود؛ هر درخواست PAPER احتمالی همچنان مشمول allowlist و سیاست PAPER-only پروژه است.
- وضعیت پیش از اقدام: APPROVED BY OWNER REQUEST; EXISTING BALE JOB RERUN ONLY; NO DIRECT SECRET ACCESS; NO LIVE ORDER/EXCHANGE.
- وضعیت: RUNNING.
#### تکمیل ACT-20261218-005 — Bale job rerun موفق
- rerun job run 50154115960، job ID جدید 154718272593؛ کل job conclusion success.
- Health Monitor output: status PASS، problems []، checked_files=8، compiled_python_files=4، active_workflows شامل چهار Workflow مورد انتظار؛ mode=read_only_no_code_or_secret_mutation.
- Bale Gateway step success؛ offset قبل و بعد هر دو 59، بنابراین هیچ update ورودی تازه‌ای در صف نبود و فرمانی از کاربر اجرا نشد.
- Daily reporting step success؛ log دقیق: REPORTING_AGENT: daily_digest_sent. reports/trade_reporting_agent/state.json از last_daily_report_date=2026-12-16 به 2026-12-17 تغییر کرد؛ processed_trade_count همچنان 266.
- health_state از FAIL قدیمی (unexpected_active_workflows روی revision پیش از PR #52) به PASS با problems=[] به‌روزرسانی شد.
- Workflow state commit: 57171d8fab921b238c31deb99f500b6a9c48f4d4؛ فقط stateهای runtime به main اضافه شدند. هیچ PAPER، سفارش، صرافی یا secret access انجام نشد.
- نتیجه: Health Monitor، poller و daily reporting در rerun موفق؛ end-to-end اجرای پیام /price باز است چون هیچ update ورودی جدیدی وجود نداشت.
- وضعیت نهایی ACT-20261218-005: PASSED_WITH_EVIDENCE برای چرخه schedule/report؛ BALE_INBOUND_COMMAND_VERIFICATION: OPEN.

### ACT-20261218-006 — trigger محدود push برای آزمون زنده Groq
- هدف/علت: ابزار GitHub متصل امکان workflow_dispatch ندارد؛ آزمون no-tools Groq پس از PR #52 آماده است اما اجرا نشده. push trigger محدود به تغییر خود فایل workflow، مسیر خودکار و کم‌اثر برای اجرای همان آزمون فراهم می‌کند.
- محدوده: فقط .github/workflows/groq_no_tools_check.yml، PROJECT_CONTROL.md، regression test موجود در tests/test_health_monitor.py و این دفتر؛ شاخه/PR/CI.
- رفتار: trigger فقط روی push به main وقتی همان فایل تشخیصی تغییر کند؛ ابتدا درخواست کوچک، درخواست 30KB فقط اگر کوچک موفق شود. permissions همچنان contents: read؛ هیچ workflow دیگر، Bale، PAPER یا سفارش اجرا نمی‌شود.
- مجوز: دستور صریح مالک برای یافتن راه جایگزین و رفع مستقل مشکل ایجنت؛ درخواست API محدود و از پیش تعریف‌شده، بدون خواندن/چاپ secret.
- پنج سند مرجع main پیش از اقدام خوانده شدند: PROJECT_CONTROL.md d570c67d7da2edc19a53facae068ea4c1cc95277؛ PROJECT_PLAN.md 1ea5618b4e7a77ae1c4dab7f50a3daf752c9ce18؛ STATE 0cd3c1baec3e71ce16bcfa665467bca2635b5901؛ PLAN a612bd9ba4abac645d687199f2ef2294cc3428d5؛ CURRENT_TASK 658c60dca3bc14844fcc9446937dcdead40c21f3.
- ریسک/اثر: پس از merge یک یا دو درخواست کوتاه/تشخیصی به Groq با secret موجود در GitHub Actions ارسال می‌شود؛ مصرف token محدود است. هیچ secret value یا prompt حساس در گزارش ثبت نمی‌شود.
- وضعیت پیش از اقدام: APPROVED BY OWNER REQUEST; BRANCH/PR/CI; GROQ DIAGNOSTIC API ONLY; NO BALE MESSAGE; NO PAPER/ORDER/EXCHANGE.
- وضعیت: RUNNING.
#### تکمیل ACT-20261218-006 — PR #61 ادغام و آزمون زنده Groq موفق
- PR #61 با squash ادغام شد؛ merge commit 241d537fe4a1b31058756e185f1c6fc3c5ab2500.
- CI run 50171381338، job 154720038989، head 7143646ca4fa00c00b4ba2c2111bf64dd893db28؛ شش suite و 77 تست موفق.
- Push-trigger diagnostic run 50171456520، job 154720306253 موفق؛ small prompt برابر 87 bytes و large prompt برابر 30,088 bytes، هر دو HTTP 200 / PASS؛ فیلدهای tools و tool_choice حذف شده بودند.
- Artifact ID 17171715228؛ هیچ تنظیم تولیدی تغییر نکرد، هیچ ابزار/Bale/PAPER/order اجرا نشد.
- وضعیت نهایی ACT-20261218-006: PASSED_WITH_EVIDENCE؛ GROQ_NO_TOOLS_LIVE: PASS.

### ACT-20261218-007 — آزمون زنده tool-call و follow-up با مسیر fallback مرکزی
- هدف/علت: no-tools probe موفق شد، اما خطای گزارش‌شده مربوط به tool-choice پس از tool result بود؛ باید مسیر واقعی call_groq و حفظ tools در follow-up را با ابزار مصنوعیِ بدون اثر جانبی آزمایش کرد.
- محدوده: فقط .github/workflows/groq_no_tools_check.yml، تست موجود tests/test_health_monitor.py و این دفتر؛ شاخه/PR/CI. در صورت نیاز تغییر کوچک در PROJECT_CONTROL.md برای توصیف رفتار workflow.
- روش: فراخوانی تابع production scripts.control_center.call_groq با یک tool schema مصنوعی echo_value؛ tool اجرا نمی‌شود و نتیجه‌اش به‌صورت ثابت به مکالمه تزریق می‌شود؛ سپس call_groq برای follow-up دوباره با همان tools فراخوانی می‌شود.
- رفتار fallback: Groq ابتدا؛ در خطای transient یا HTTP 400 با hint=tool_choice_conflict، Nabeghe سپس Z.ai طبق منطق ادغام‌شده PR #57. فقط نام provider و PASS/FAIL گزارش می‌شود؛ متن prompt/response و کلیدها چاپ نمی‌شوند.
- مجوز: دستور مالک برای حل مستقل مشکل ایجنت و استفاده از راه‌های جایگزین؛ فقط درخواست‌های synthetic به APIهای مدل، بدون ارسال پیام Bale یا اجرای ابزار واقعی.
- ریسک/اثر: چند درخواست کوتاه به Groq و در صورت نیاز provider fallback؛ هیچ secret value، پیام کاربر، داده خصوصی، workflow معاملاتی یا سفارش استفاده نمی‌شود.
- وضعیت پیش از اقدام: APPROVED BY OWNER REQUEST; SYNTHETIC PROVIDER TEST ONLY; NO BALE MESSAGE; NO PAPER/ORDER/EXCHANGE.
- وضعیت: RUNNING.
#### نتیجه نخستین ACT-20261218-007 — توقف پیش از درخواست tool-call
- run `50171936567`، job `154721973312`: no-tools small/large هر دو HTTP 200 / PASS؛ مرحله synthetic tool-call با `ModuleNotFoundError: No module named 'scripts'` متوقف شد.
- خطا در import آزمایش stdin بود؛ هیچ درخواست tool-call به Groq یا fallback ارسال نشد و هیچ tool اجرا نشد. این خطا از provider یا production control_center نیست.
- لاگ env نشان داد NABEGHE_API_KEY در GitHub Actions خالی است؛ ZHIPU_API_KEY پیکربندی شده. مقدار secret هرگز خوانده/چاپ نشد.
- اصلاح: افزودن repository root از `Path.cwd()` به `sys.path` پیش از import تابع production؛ regression test برای همین bootstrap. سپس push-trigger همان diagnostic دوباره اجرا می‌شود.
#### نتیجه دوم ACT-20261218-007 — مخزن در Workflow تشخیصی checkout نشده بود
- run `50172303626`، job `154723262282`: no-tools small/large هر دو PASS؛ مرحله tool-call پس از اصلاح sys.path با پیام `Repository root not found` متوقف شد.
- علت ریشه‌ای دوم: workflow تشخیصی قبلاً برای درخواست مستقیم HTTP نیازی به checkout نداشت؛ بنابراین فایل scripts/control_center.py در runner وجود نداشت. هیچ درخواست tool-call یا fallback ارسال نشد و هیچ tool اجرا نشد.
- اصلاح: افزودن actions/checkout@v4 پیش از مرحله synthetic probe؛ permissions workflow همچنان contents: read. تست موجود نیز وجود checkout را الزام می‌کند.
#### تکمیل ACT-20261218-007 — tool-call/follow-up زنده موفق
- PR #62 با squash ادغام شد؛ merge commit c27fbe66676048dd725fe4f66f48b32daa4d28a5؛ probe synthetic tool-call/follow-up اضافه شد.
- run 50171936567 پیش از API tool-call به‌علت import path متوقف شد؛ run 50172303626 پس از bootstrap همچنان پیش از API به‌علت نبود checkout متوقف شد. در هر دو run، no-tools small/large PASS بود و هیچ tool-call API یا ابزار واقعی اجرا نشد.
- PR #63 با squash ادغام شد؛ merge commit 0761d6602f2e7803c794fe8933d1a3c3ae95d66a؛ sys.path bootstrap و regression test اضافه شد. CI run 50172185740، شش suite و 78 تست موفق.
- PR #64 با squash ادغام شد؛ merge commit 1fcb55969a7d1b934686646b84645bfc7373dee9؛ checkout repository با contents:read و regression test اضافه شد. CI run 50172454377، شش suite و 78 تست موفق.
- live diagnostic run 50172550557، job 154724127802، کل job success؛ no-tools small=87 bytes و large=30,088 bytes هر دو HTTP 200 / PASS؛ tool-call probe و follow-up PASS.
- provider در هر دو مرحله groq بود؛ TOOL_EXECUTED=false؛ artifact ID 17170981752. بنابراین Groq مسیر tool-call و follow-up را در شرایط آزمایشی واقعی پشتیبانی کرد؛ fallback live لازم نشد.
- NABEGHE_API_KEY در محیط diagnostic خالی بود و ZHIPU_API_KEY پیکربندی شده بود؛ هیچ secret value چاپ یا خوانده نشد. fallback live همچنان اثبات نشده؛ مسیر mock در PR #57 PASS است.
- نتیجه: no-tools و tool-call/follow-up از مسیر production call_groq زنده PASS؛ هیچ پیام Bale، repo tool، PAPER، سفارش یا صرافی اجرا نشد.
- وضعیت نهایی ACT-20261218-007: PASSED_WITH_EVIDENCE برای Groq no-tools و tool-call/follow-up؛ LIVE_FALLBACK: OPEN؛ BALE_INBOUND_COMMAND: OPEN.

### ACT-20261218-008 — ثبت شواهد آزمون واقعی ورودی بله و آغاز T1
- زمان UTC: 2026-12-17/18؛ آزمون Bale در 2026-12-17T22:41:13Z تا 2026-12-17T22:41:18Z و بازبینی مستندات در 2026-12-18.
- عامل: ChatGPT / GitHub repository connector؛ حالت تحلیل و مستندسازی.
- هدف/علت: حل تناقض گزارش READ_ONLY_CONTENT درباره دریافت پیام؛ همگام‌سازی اسناد ضدفراموشی؛ بازکردن مسیر T1 پس از مشاهده شواهد ورودی واقعی.
- محدوده: فقط docs/STATE.md، docs/PLAN.md، docs/CURRENT_TASK.md و این دفتر در شاخه مستنداتی؛ بدون تغییر کد، Gateway، workflow، secret، credential، حساب یا تنظیمات.
- مجوز: درخواست صریح مالک برای حل مشکلات، به‌روزرسانی دفاتر و شروع مرحله اتصال ابزارها؛ این رکورد مجوز معامله، سفارش، dispatch یا تغییر Gateway نیست.
- پنج سند مرجع main پیش از اقدام خوانده شدند: PROJECT_CONTROL.md 859974771b564b1a43cc4ff8ad9dbe3c408b4d2a؛ PROJECT_PLAN.md 1ea5618b4e7a77ae1c4dab7f50a3daf752c9ce18؛ docs/STATE.md 46df844493e743531ca4ef99d0a64133d13f866a؛ docs/PLAN.md a612bd9ba4abac645d687199f2ef2294cc3428d5؛ docs/CURRENT_TASK.md 93082d3e783e9b4786386053cdd881be0ad80436.
- شواهد اولیه: پیام Bale با شناسه آزمون BALE-E2E-20261218-01 پاسخ گرفت؛ commit 51039da5f2b466ed5360526b1c6c8a04c36d19d4 در 22:41:18Z توسط Bale Control Center ثبت شد و diff نشان داد .bale_state.json از offset 59 به 60 تغییر کرده؛ health_state.json در 22:41:13Z با status=PASS و problems=[] تازه شده است. این شواهد، دریافت حداقل یک update و اجرای Gateway را پشتیبانی می‌کند؛ چون خود update_id/message_id در artifact موجود نیست، تطبیق قطعی همان update با شناسه آزمون همچنان محدودیت ثبت است.
- تفسیر READ_ONLY_CONTENT: این حالت عمداً ابزار و Workflow را مسدود می‌کند؛ بنابراین مدل نمی‌توانست log زنده را بخواند. پاسخ «دسترسی به event/log ندارم» به معنی عدم دریافت پیام نبود؛ فقط محدودیت مشاهده مستقیم گزارشگر بود. دریافت پیام و پاسخ‌گویی با شواهد مستقل GitHub corroborate شده‌اند.
- ریسک/اثر: فقط مستندات و دفتر؛ هیچ درخواست API جدید، پیام Bale، workflow dispatch، PAPER، سفارش یا عملیات صرافی انجام نمی‌شود.
- وضعیت پیش از اقدام: APPROVED BY OWNER REQUEST; DOCS/LEDGER ONLY; NO GATEWAY/WORKFLOW/CODE CHANGE; NO PAPER/ORDER/EXCHANGE.
- وضعیت: RUNNING.

#### تکمیل ACT-20261218-008 — دفاتر همگام و T1 آغاز شد
- read-back پس از تغییر: docs/STATE.md blob fd97955a74952e0b8852fbc9f814a7c972c64fe7 و 49 خط (در سقف 50 خط)؛ docs/PLAN.md blob 5fa219b12e38311fd166a21feff5d9b5e17e9c39؛ docs/CURRENT_TASK.md blob 2a82cba4f957eedf06aa9a2b3df322855312c313.
- docs/PLAN.md اکنون READ_ONLY_CONTENT را از نبود رویداد زنده تفکیک می‌کند و معیارهای شواهد Bale و محدودیت update_id/message_id را به همه عامل‌های متکی بر پنج سند ابلاغ می‌کند.
- CURRENT_TASK از انتظار پیام ورودی به تکمیل T1 ماتریس ابزارهای مستقل تغییر کرد؛ بهبود ثبت metadata بله به‌عنوان کار باز و نیازمند محدوده/مجوز جدا باقی ماند.
- نتیجه: شواهد دریافت واقعی update و اجرای Gateway قوی و هم‌زمان‌اند (offset 59→60، health PASS، پاسخ Bale و commit state)، اما چون update_id/message_id ثبت نشده، انتساب قطعی یک update به شناسه آزمون هنوز محدود است.
- هیچ کد، Gateway، workflow، secret، credential، حساب، PAPER یا سفارش تغییر/اجرا نشد. هیچ merge یا dispatch معاملاتی انجام نشد.
- وضعیت مستندات و دفتر: PASSED_WITH_EVIDENCE؛ مرحله T1: RUNNING؛ ثبت metadata دقیق Bale: OPEN.

- ادغام و read-back نهایی: PR #66 با squash ادغام شد؛ merge commit b432b65dfe4a8a9f758745946651c99e6b229528. STATE پس از ادغام 50 خط و CURRENT_TASK شامل PR #66 است. وضعیت ACT-20261218-008: PASSED_WITH_EVIDENCE برای شواهد Bale و همگام‌سازی اسناد؛ T1 همچنان RUNNING.

### ACT-20261218-009 — ممیزی read-only ابزارهای اتصال و cross-check
- زمان UTC: 2026-12-17/18؛ جست‌وجو و بررسی اسناد رسمی/Plugin Directory و آزمون connector موجود در همین جلسه.
- عامل/ابزار: ChatGPT؛ وب برای مستندات عمومی، Plugin Directory برای کشف اتصال، Windsor.ai موجود برای خواندن Yahoo Finance.
- هدف: ادامه T1 و تعیین مسیر اتصال read-only بدون ساخت کد/Workflow یا اتصال حساب صرافی.
- نکته انطباق: این رکورد پس از انجام بخشی از جست‌وجوها نوشته می‌شود؛ پیش‌ثبت پیش از همه جست‌وجوها انجام نشد. این انحراف رویه‌ای عمداً ثبت می‌شود و به‌عنوان رعایت کامل دفتر جا زده نمی‌شود. از این نقطه به بعد تغییرات فقط پس از ثبت انجام می‌شود.
- محدوده مجاز: خواندن مستندات رسمی، جست‌وجوی Plugin Directory، خواندن connector موجود Yahoo Finance و مستندسازی. بدون ثبت‌نام، خرید، نصب، اتصال حساب، credential، API key، wallet، workflow، کد یا سفارش.
- شواهد: مستندات رسمی Aster/Hyperliquid/KuCoin/Wallex endpointهای عمومی را تعریف می‌کنند؛ وب نتوانست Aster/Wallex را به‌صورت endpoint زنده باز کند و پاسخ KuCoin در ابزار وب داده قدیمی/cached بود، پس هیچ‌یک PASS زنده نیستند. Hyperliquid نیازمند POST JSON است و در ابزارهای متصل فعلی HTTP POST دلخواه موجود نیست.
- کشف اتصال: Plugin Directory اتصال تخصصی Aster/Hyperliquid/KuCoin/Wallex، Activepieces یا Gainium را برای این نشست نشان نداد. Windsor.ai connector yahoo_finance_price با account موجود 2141 (BTC-USD, ETH-USD) قابل خواندن است؛ get_fields موفق شد؛ get_data تعداد 2748 ردیف تاریخی 2026-12-17 برگرداند، اما پاسخ صریحاً cached بود و plan فعلی refresh درخواستی/ساعتی را ندارد؛ بنابراین فقط cross-check تاریخی/تاخیری، نه live venue feed.
- Gainium: Free plan رسمی 250 bot credits و 0 consumable credits، single-pair bots و فهرست Bybit/Bitget/KuCoin/Hyperliquid/Aster؛ backtestهای server-side از MCP/API مصرف‌کننده consumable credits هستند. مستند MCP read-only connector را معرفی می‌کند، اما Plugin Directory این نشست Gainium را ارائه نکرد. Aster beta به wallet/deposit و مجوز trade-only builder wallet نیاز دارد و مستند می‌گوید beta testers live trade می‌کنند؛ Paper Trading help page فهرست exchanges را بدون Aster ذکر می‌کند، در حالی که صفحه محصول Aster paper را ادعا می‌کند؛ تناقض حل‌نشده. Wallex نیز در فهرست پوشش Gainium نیست. بنابراین انتخاب مرجع/اتصال نمی‌شود.
- Tradoor Terminal: live market data برای 26 venue و paper trading محدود به Binance BTC/ETH/SOL perpetual؛ برای چرخه PAPER چهار venue کافی نیست.
- Activepieces: گزینه orchestration سبک باقی می‌ماند (Free 1,000 credits/month، webhook/MCP)، اما موتور پژوهش/رژیم/اجرا نیست و اتصال آن به همین نشست/Price_bot اثبات نشده.
- وضعیت: RUNNING؛ T1 همچنان ناقص، T3 proof-of-connection چهار venue OPEN. هیچ API خصوصی، سفارش، PAPER یا اتصال حساب انجام نشد.

#### تکمیل ACT-20261218-009 — T1 تکمیلی ثبت شد
- read-back: docs/INDEPENDENT_TOOLS_AUDIT_2026-12-12.md blob c8c244696e3a5deec3be2898eb0ad04a79b3dd6e؛ PROJECT_PLAN.md blob 0040c81e7a76cd1f41e2256ca7704bf9481958c4؛ docs/STATE.md blob 041c3260534333d9c1d34e48c4e79be7d77eb285 (50 خط)؛ docs/CURRENT_TASK.md blob 689602906632ceb282025020974d859e6122acc8.
- تصمیم T1 فعلی: هیچ‌کدام از Gainium/Tradoor/Activepieces به‌عنوان ابزار کامل چهار venue انتخاب نشد؛ Activepieces فقط orchestration، Yahoo Finance فقط cross-check cached، API رسمی هر venue مرجع داده باقی می‌ماند.
- وضعیت نهایی ACT-20261218-009: PASSED_WITH_EVIDENCE برای جست‌وجو و ثبت مستندات؛ T1 همچنان RUNNING؛ T3 CONNECTIVITY OPEN؛ نقص پیش‌ثبت جست‌وجوها به‌عنوان انحراف رویه‌ای ثبت شد.
- هیچ نصب، خرید، اتصال حساب، credential، API key، wallet، workflow، کد، PAPER یا سفارش انجام نشد.

### ACT-20261218-010 — اصلاح سقف خواندن اسناد مرجع مرکز فرماندهی
- زمان UTC: 2026-12-18.
- عامل: ChatGPT / GitHub repository connector؛ بررسی فقط‌خواندنی اسناد و کد، سپس اصلاح محدود در شاخه مستقل.
- هدف/علت: خطای واقعی Bale با متن `Mandatory project documents exceed the safe context budget`; محاسبه دقیق پنج سند main برابر 201,993 کاراکتر است و سقف فعلی 200,000، پس گیت 1,993 کاراکتر کم می‌آورد.
- اسناد مرجع main پیش از اقدام دوباره خوانده شدند: PROJECT_CONTROL.md 859974771b564b1a43cc4ff8ad9dbe3c408b4d2a؛ PROJECT_PLAN.md 0040c81e7a76cd1f41e2256ca7704bf9481958c4؛ docs/STATE.md 041c3260534333d9c1d34e48c4e79be7d77eb285؛ docs/PLAN.md 5fa219b12e38311fd166a21feff5d9b5e17e9c39؛ docs/CURRENT_TASK.md 689602906632ceb282025020974d859e6122acc8.
- محدوده: فقط `scripts/project_control.py`، `tests/test_project_control.py` و همین دفتر؛ شاخه fix/project-document-source-budget-20261218؛ PR جداگانه برای review/CI. هیچ تغییری در Gateway، poller، workflow، secrets، حساب یا کد معاملاتی.
- طرح فنی: تفکیک سقف خواندن/اعتبارسنجی محلی کامل اسناد از سقف brief ارسالی به مدل؛ افزایش سقف source-read به 250,000 با حاشیه 48,007 کاراکتر؛ حفظ سقف مدل 20,000 و هدف 18,000 در control_center؛ بهبود خطا برای چاپ total/limit؛ regression test برای اندازه واقعی پنج سند و fail-closed در بودجه سفارشی.
- مجوز: درخواست قبلی مالک برای حل مشکلات و به‌روزرسانی دفاتر؛ فقط اصلاح محدود و برگشت‌پذیر با PR. این مجوز شامل merge نیست؛ قواعد PROJECT_CONTROL درباره عدم merge بدون تأیید جداگانه رعایت می‌شود.
- ریسک/اثر: خواندن کامل و بدون truncation حفظ می‌شود؛ brief مدل همچنان bounded است. تغییر سقف منبع نباید به سقف prompt مدل تعمیم یابد.
- وضعیت پیش از اقدام: RUNNING؛ branch مستقل ایجاد شد؛ هیچ کد یا فایل هنوز تغییر نکرده است.

#### نتیجه میانی ACT-20261218-010
- تغییرات روی شاخه مستقل اعمال و PR #67 ایجاد شد: https://github.com/David212law/Price_bot/pull/67؛ head اولیه 2caed97ff89ae8e4ceb69103bbc55e40d9e96f02.
- `scripts/project_control.py`: source-read budget برابر 250,000 شد؛ خطای budget اکنون total_chars و limit_chars را نمایش می‌دهد.
- `tests/test_project_control.py`: دو regression test برای اندازه واقعی پنج سند و جزئیات خطا افزوده شد؛ تست قبلی fail-closed بدون truncation حفظ شد.
- GitHub Actions run 50185736964 / job 154769880483 هنوز QUEUED است؛ بنابراین هیچ تست CI را PASS اعلام نمی‌کنم و PR ادغام نشده است.
- سقف prompt مدل در `scripts/control_center.py` دست‌نخورده باقی مانده: target 18,000 و hard limit 20,000. هیچ Gateway/poller/workflow/secret/account/PAPER/order تغییر یا اجرا نشده است.
- وضعیت: RUNNING; انتظار شواهد CI و read-back نهایی. تا merge شدن PR، main همچنان با سقف قدیمی 200,000 و خطای فعلی روبه‌رو است.


#### تحلیل شکست CI و اصلاح ACT-010
- CI run 50185820474 / job 154770165014 شکست خورد؛ 29/32 تست این suite موفق و سه تست دروازه deterministic sequence با خطای تاریخ متوقف شدند.
- علت دقیق: docs/STATE.md نوشته بود آخرین به‌روزرسانی 2026-12-18 (UTC)، در حالی که runner گیت‌هاب هنوز در UTC روز 2026-12-17 بود. گیت تاریخ به‌درستی fail-closed کرد؛ این خطا ناشی از برچسب UTC نادرست روی تاریخ محلی بود، نه نقص سقف source-read.
- اصلاح محدود: تاریخ سربرگ STATE به 2026-12-17 (UTC) تصحیح شد؛ تاریخ انقضا 2026-12-20 و منطق کنترل تاریخ دست‌نخورده ماند. هیچ کنترل ایمنی حذف یا تضعیف نشد.
- انتظار: اجرای مجدد CI روی head جدید و read-back پنج سند. وضعیت همچنان RUNNING تا PASS کامل.

#### نتیجه نهایی ACT-20261218-010
- PR #67 با روش squash در main ادغام شد؛ merge commit: 5db0a32119a250fa0e425661fc148dd2d6d83c46.
- CI run 50186359725 / job 154772002778 روی head نهایی PR با conclusion=success؛ نصب وابستگی‌ها، compile دو بخش و مرحله unit tests همگی موفق شدند.
- Read-back main پس از merge: پنج سند مرجع دوباره خوانده شدند؛ مجموع دقیق 201,993 کاراکتر؛ سقف source-read در scripts/project_control.py برابر 250,000؛ docs/STATE.md تاریخ UTC را 2026-12-17 و اعتبار را تا 2026-12-20 اعلام می‌کند؛ فایل STATE دقیقاً 50 خط است.
- سقف prompt مدل در scripts/control_center.py بدون تغییر باقی ماند: hard limit 20,000 و target 18,000. هیچ سندی truncate نشده و خطای oversize اکنون total_chars/limit_chars را گزارش می‌کند.
- نتیجه ACT-010: PASSED_WITH_EVIDENCE برای اصلاح کد/تست/مستندات و merge. محدودیت: هنوز اجرای واقعی READ_ONLY_CONTENT در Bale پس از merge انجام نشده؛ پس رفع عملیاتی در ورودی واقعی تا rerun/poll بعدی تأیید نهایی نمی‌شود.


### ACT-20261218-011 — جلوگیری از گم‌شدن/اجرای تکراری پیام‌های Bale و ثبت metadata امن
- زمان UTC: 2026-12-17/18.
- محرک: مالک صریحاً خواست مشکلات ایجنت Bale بدون توقف برای مجوزهای تکراری حل شوند و قواعد ضدفراموشی برای ChatGPT و عامل اجرا شوند.
- شواهد اولیه: در scripts/bale_gateway.py مقدار next_offset پیش از پردازش تعیین می‌شود و در انتهای حلقه بدون تفکیک موفقیت پردازش ذخیره می‌شود؛ خطای subprocess یا شکست ارسال پاسخ می‌تواند وضعیت offset را با تحویل واقعی پاسخ ناسازگار کند. فایل state فعلی فقط offset دارد و update_id/message_id را برای ممیزی ذخیره نمی‌کند.
- هدف: پردازش امن و قابل بازیابی updateها، جلوگیری از اجرای دوباره درخواست نامطمئن پس از crash، ذخیره offset فقط پس از تعیین تکلیف پیام، نوشتن اتمیک state و ثبت metadata غیرحساس (update_id/message_id/timestamp/status) بدون متن پیام، chat id، token یا secret.
- محدوده: شاخه fix/bale-offset-transaction-20261218؛ scripts/bale_gateway.py و تست‌های مستقل tests/test_bale_gateway.py؛ فقط PR و CI. workflow فقط در صورت ضرورت اثبات‌شده و در محدوده مجاز تغییر می‌کند؛ در غیر این صورت دست‌نخورده می‌ماند.
- مجوز: دستور صریح مالک در همین گفتگو برای حل مشکلات عامل Bale و عدم توقف برای مجوز/کمک مجدد؛ هیچ مجوزی برای خواندن/چاپ secrets، دسترسی حساب، ارسال سفارش، اجرای PAPER، تغییر مجوز صرافی یا انتشار پیام خارج از مسیر عادی ربات ایجاد نمی‌کند.
- ریسک/کنترل: حفظ schema قدیمی offset برای سازگاری؛ اگر state خراب/ناخوانا باشد از offset صفر شروع نشود؛ اگر پیام در وضعیت نامطمئن پس از crash باشد، برای جلوگیری از اجرای دوباره خودکار، عامل آن را با پیام وضعیت نامطمئن علامت‌گذاری کند؛ ارسال ناموفق نباید offset را جلو ببرد. هر متن ورودی محرمانه در state/log ثبت نشود.
- پیش از اقدام: پنج سند مرجع main خوانده شدند: PROJECT_CONTROL.md 859974771b564b1a43cc4ff8ad9dbe3c408b4d2a؛ PROJECT_PLAN.md 0040c81e7a76cd1f41e2256ca7704bf9481958c4؛ docs/STATE.md 74c26dc980a5e5bccf1bee4e3b1ba6653e939f74؛ docs/PLAN.md 5fa219b12e38311fd166a21feff5d9b5e17e9c39؛ docs/CURRENT_TASK.md 53d97b592169622b94419c0336a5197579a8daad.
- وضعیت پیش از اقدام: RUNNING؛ branch مستقل ایجاد شد؛ هیچ تغییر عملیاتی یا پیام Bale در این مرحله انجام نشده است.


#### ACT-20261218-011 follow-up — بازیابی خودکار پس از گم‌شدن update قبلی در poll
- محرک: بازبینی پس از ادغام PR #68 نشان داد اگر journal دارای in_progress باشد اما Bale در poll بعدی فقط update با شناسه جدیدتر برگرداند، Gateway برای جلوگیری از اجرای دوباره fail-closed می‌ماند و درخواست‌های جدید را نیز متوقف می‌کند.
- هدف: ثبت درخواست قبلی به‌عنوان interrupted_not_replayed بدون اجرای مجدد؛ اطلاع‌رسانی امن به مالک؛ سپس ادامه پردازش update جدیدتر. حفظ last_interrupted جدا از last_processed برای از دست نرفتن ممیزی.
- محدوده: شاخه fix/bale-pending-recovery-20261218؛ فقط scripts/bale_gateway.py، tests/test_bale_gateway.py و دفتر اقدام؛ PR/CI. بدون تغییر Bale poller workflow، secret، token، PAPER، سفارش یا حساب.
- مجوز: همان دستور صریح مالک در پیام جاری برای تکمیل اصلاحات ایجنت Bale؛ محدود به قابلیت بازیابی پیام و جلوگیری از اجرای دوباره.
- وضعیت پیش از اقدام: RUNNING؛ branch مستقل ایجاد شد؛ پنج سند مرجع در main پیش از اقدام خوانده شدند (hashها در ACT-011 اصلی).

#### نتیجه نهایی ACT-20261218-011 — PR #68 و #69
- PR #68 با squash ادغام شد؛ merge commit 41401014346b360fa4135d9ad8e42ce19cf01db0؛ CI run 50186802852 / job 154773548710 conclusion=success؛ 9 تست اختصاصی Gateway و تمام suiteهای کنترل‌سنتر موفق.
- PR #69 با squash ادغام شد؛ merge commit d61d1fd4f18f9054d3f3fbe58a59b727468f93e4؛ CI run 50187001876 / job 154774234548 conclusion=success؛ 10 تست اختصاصی Gateway و تمام suiteها موفق.
- قابلیت‌ها: سازگاری state قدیمی offset-only؛ fail-closed برای state خراب؛ نوشتن اتمیک؛ ذخیره in_progress پیش از اجرای مدیر؛ عدم جلو بردن offset در صورت شکست ارسال؛ ثبت update_id/message_id/timestamp/status بدون متن پیام/chat id/token؛ عدم اجرای خودکار دوباره درخواست با نتیجه نامشخص؛ بازیابی صف جدیدتر پس از interrupted قبلی.
- Read-back main: scripts/bale_gateway.py، tests/test_bale_gateway.py و workflow تست تأیید شدند. .bale_state.json در لحظه بررسی legacy و فقط دارای offset=62 بود؛ اجرای بعدی با کد جدید metadata جدید را ثبت می‌کند.
- محدودیت: هنوز poll واقعی Bale پس از merge با پیام جدید و تطبیق update_id/message_id/offset/job انجام نشده؛ هیچ پیام واقعی از این نشست ارسال نشده و هیچ secret خوانده/چاپ نشده. بنابراین ACT-011 برای کد/CI PASSED_WITH_EVIDENCE، اما live E2E همچنان OPEN است.


### ACT-20261218-012 — راستی‌آزمایی E2E زنده پس از PR #67 تا #69 و همگام‌سازی دفاتر
- زمان UTC: 2026-12-18.
- عامل: ChatGPT / GitHub repository connector.
- محرک: درخواست مالک برای تکمیل مشکلات ایجنت Bale، اجرای الگوی ضدفراموشی و به‌روزرسانی/بازخوانی دفاتر بدون توقف برای مجوزهای تکراری.
- هدف: راستی‌آزمایی مستقل اجرای آزمون BALE-E2E-20261218-02، ثبت دقیق شواهد در STATE/CURRENT_TASK و action_ledger و جلوگیری از ادعای حل کامل فراتر از شواهد.
- محدوده: خواندن پنج سند مرجع main، Gateway، workflow، state، health monitor، آخرین workflow run/job و دفتر اقدامات؛ سپس به‌روزرسانی مستندات وضعیت و دفتر. بدون تغییر کد/Workflow/secret/تنظیمات/حساب، بدون پیام Bale جدید، بدون PAPER یا سفارش.
- مجوز: دستور صریح مالک در پیام جاری برای تکمیل مشکلات ایجنت Bale و به‌روزرسانی/مطالعه دفاتر؛ محدود به اصلاحات مستنداتی و تشخیص read-only.
- ریسک/کنترل: حفظ اسناد مرجع و کد عملیاتی؛ ثبت فقط شناسه‌های فنی غیرحساس؛ عدم افشای متن پیام، chat id یا credential؛ نتیجه E2E فقط به اندازه شواهد واقعی اعلام شود.
- اسناد پیش از اقدام خوانده شدند: PROJECT_CONTROL.md (blob 859974771b564b1a43cc4ff8ad9dbe3c408b4d2a)، PROJECT_PLAN.md (0040c81e7a76cd1f41e2256ca7704bf9481958c4)، docs/STATE.md (ca3d107e4c9635f20297d4b21f682f3fd1f2d954)، docs/PLAN.md (9380f16e3ef994a3fcbd9f6518d96da953349fc6)، docs/CURRENT_TASK.md (8da93ae879561461e87ec90f8e932e34dbc41ce5).
- شواهد اولیه: run 50189971485، workflow Bale AI Control Center، event=workflow_dispatch، conclusion=success؛ job 154784490151 success. مراحل Health Monitor، پردازش Bale و ذخیره state موفق؛ reporting steps برای این event به‌درستی skipped. .bale_state.json: update_id=62، message_id=2054، status=completed، offset=63. commit state 6e52cd58d2e4c0906f50d147c36f92890e626516. health_state: PASS، problems=[]، checked_at_utc=2026-12-18T00:11:18.219162+00:00. artifact count=0.
- وضعیت پیش از همگام‌سازی دفاتر: RUNNING؛ ثبت شواهد و اصلاح STATE/CURRENT_TASK هنوز انجام نشده است.


#### نتیجه نهایی ACT-20261218-012
- پنج سند مرجع در main پیش از اقدام خوانده شدند؛ docs/PLAN.md از قبل آزمون‌های ضدفراموشی و الزامات Gateway را پوشش می‌داد و به تغییر سیاستی نیاز نداشت. PROJECT_CONTROL.md و PROJECT_PLAN.md نیز اسناد قواعد/اهداف هستند و عمداً برای ثبت رویداد روزانه تغییر نکردند.
- run 50189971485 و job 154784490151 هر دو conclusion=success؛ Health Monitor step success؛ Process authorized Bale commands step success؛ Save central Bale and PAPER reporting state step success. سه step شرطی مربوط به PAPER/reporting برای workflow_dispatch skipped شدند؛ هیچ PAPER اجرا نشد. Artifacts=0.
- state read-back: update_id=62، message_id=2054، status=completed، offset=63؛ commit 6e52cd58d2e4c0906f50d147c36f92890e626516. health_state read-back: status=PASS، problems=[]، checked_at_utc=2026-12-18T00:11:18.219162+00:00.
- docs/STATE.md به‌روزرسانی شد (commit 0cd9a465f36a7698e7becd2015b63f026266941e؛ 49 خط، زیر سقف 50 خط) و docs/CURRENT_TASK.md به‌روزرسانی شد (commit f0e16c624f59966e5bdc0fe37306c2d7e726a8db). تغییرات شامل نتیجه E2E-02، مرز شواهد و اقدام بعدی است.
- محدودیت باقی‌مانده: مسیر عادی زنده تأیید شد؛ fault-injection زنده برای interrupted recovery عمداً روی poller عملیاتی انجام نشد. بازیابی interrupted با 10 regression test در CI پوشش داده شده است. نبود artifact مانع دریافت شواهد مستقیم از فایل گزارش داخل runner است؛ metadata و job/state commit مستقل موجودند.
- وضعیت ACT-012: PASSED_WITH_EVIDENCE برای آزمون مسیر عادی زنده و همگام‌سازی اسناد؛ قابلیت بازیابی پس از crash در محیط production هنوز فقط با regression/CI اثبات شده و به‌عنوان محدودیت باز باقی می‌ماند. هیچ کد، Workflow، secret، حساب، PAPER یا سفارش تغییر/اجرا نشد.


### ACT-20261218-013 — بستن مسیر fail-open در Health Monitor درگاه Bale
- زمان UTC: 2026-12-18.
- عامل: ChatGPT / GitHub repository connector.
- محرک: بازبینی کد پس از E2E-02 نشان داد مرحله Health Monitor در bale_chat.yml دارای continue-on-error=true است؛ در نتیجه FAIL سلامت می‌تواند به Gateway اجازه ادامه poll/پردازش بدهد.
- هدف: تضمین توقف workflow پیش از poller وقتی Health Monitor با خطا/FAIL پایان می‌یابد؛ هم‌راستاسازی با fail-closed و جلوگیری از مصرف پیام در وضعیت ناسالم.
- محدوده پیشنهادی: حذف continue-on-error از همان مرحله در .github/workflows/bale_chat.yml و افزودن regression test ایستا که blocking بودن Health Monitor و ترتیب آن پیش از Gateway را اثبات کند؛ branch/PR/CI و read-back. هیچ تغییر دیگری.
- مجوز: دستور صریح مالک در همین گفتگو برای رفع کامل مشکلات ایجنت Bale بدون درخواست مجوزهای تکراری؛ تغییر محدود و برگشت‌پذیر با PR و CI.
- ریسک/کنترل: اگر Health Monitor FAIL شود، کل job متوقف و پیام جدید پردازش/مصرف نمی‌شود؛ ممکن است درخواست منتظر poll بعدی بماند که رفتار ایمن‌تر از ادامه در وضعیت ناسالم است. بدون تغییر token/secret، متن پیام، PAPER، سفارش یا حساب.
- اسناد پیش از اقدام: پنج سند مرجع main همین نوبت خوانده شدند؛ PROJECT_CONTROL.md 859974771b564b1a43cc4ff8ad9dbe3c408b4d2a؛ PROJECT_PLAN.md 0040c81e7a76cd1f41e2256ca7704bf9481958c4؛ docs/STATE.md bc4402e5e7273640e0c6f1d0635e32cafeae97b8؛ docs/PLAN.md 9380f16e3ef994a3fcbd9f6518d96da953349fc6؛ docs/CURRENT_TASK.md 3b852eb52e154966e78b122cced602d21c4ef400.
- وضعیت پیش از اقدام: RUNNING؛ branch هنوز ساخته نشده و فایل عملیاتی تغییر نکرده است.


#### نتیجه نهایی ACT-20261218-013
- PR #70 با squash در main ادغام شد؛ merge commit a0771c10d82c17c56d9aa56593950893d36b1bab.
- تغییر عملیاتی: continue-on-error از مرحله Run central repository health monitor حذف شد؛ اکنون شکست Health Monitor کل job را پیش از poller متوقف می‌کند. Gateway، مدل، secretها و منطق معاملات تغییر نکردند.
- Regression test جدید در tests/test_health_monitor.py ترتیب Health Monitor قبل از Gateway و نبود continue-on-error در همان مرحله را assert می‌کند.
- CI run 50191290645 / job 154789022779: conclusion=success؛ نصب وابستگی‌ها، compile control center، compile research engine و تمام unit tests موفق.
- Read-back main: .github/workflows/bale_chat.yml blob 8deb084b6aadf26604b134c5bc950eac407d9c91 بدون continue-on-error؛ tests/test_health_monitor.py blob 385ff76ca54533b77ea98f88203e02237d11a34e دارای regression test؛ PR #70 merged=true.
- محدودیت: رفتار fail-closed در CI و ساختار workflow تأیید شد؛ هنوز scheduled production run پس از PR #70 برای تأیید عملی مسیر سالم ثبت نشده است. fault-injection زنده عمداً روی poller عملیاتی اجرا نمی‌شود؛ سناریوهای interrupted در تست‌های Gateway پوشش داده شده‌اند.
- وضعیت ACT-013: PASSED_WITH_EVIDENCE برای اصلاح، CI و read-back؛ تأیید scheduled production run پس از merge در پیگیری باقی است. هیچ secret، حساب، PAPER یا سفارش واقعی استفاده نشد.


#### همگام‌سازی نهایی دفاتر ACT-013
- docs/STATE.md به commit `d2fdbc1490bb271b7130dffb05f1f5c3e5f7b1f9` به‌روزرسانی شد؛ 49 خط باقی ماند.
- docs/CURRENT_TASK.md به commit `e1ff65bf4659b1309acba4554163fa42785dd45a` به‌روزرسانی شد؛ PR #70 و CI موفق ثبت شدند و اجرای schedule پس از merge به‌عنوان پیگیری باقی ماند.
- docs/PLAN.md تغییر نکرد؛ قواعد A2/A3 و آزمون‌های ضدفراموشی از قبل این کنترل fail-closed را پوشش می‌دهند. PROJECT_CONTROL.md و PROJECT_PLAN.md نیز به‌عنوان اسناد مرجع قواعد/اهداف دست‌نخورده ماندند.
- بازخوانی نهایی پنج سند مرجع، docs/STATE.md، docs/CURRENT_TASK.md، action_ledger، Gateway workflow، regression test، .bale_state.json و health_state.json از main انجام و PASS شد؛ STATE=49 خط؛ PR #70 و commit ادغام نیز read-back شدند.


#### تکمیل جزئیات CI برای ACT-013
- Job log با شناسه 154789022779 بازخوانی شد؛ هفت suite مجموعاً 90 تست را با نتیجه OK اجرا کردند. suite سلامت 10 تست داشت و test_bale_workflow_blocks_when_health_monitor_fails در log اجراشده دیده شد؛ suite Gateway نیز 10 تست موفق داشت.
- این مدرک، صرفاً صحت regression/CI را ثابت می‌کند؛ اجرای production schedule پس از PR #70 همچنان تا مشاهده run بعدی باز است.

### ACT-20261218T070545Z-82EB0E — پیش از اقدام
- زمان UTC: 20261218T070545Z
- عامل: central_manager
- اقدام: provider_model_request
- هدف/علت: تحلیل درخواست و تصمیم‌گیری برای انتخاب ابزار مجاز.
- مجوز: درخواست مالک؛ بدون تغییر مخزن مگر ابزار مجاز و مجوز صریح
- محدوده: ارائه‌دهنده مدل و prompt کنترل‌شده
- ریسک/اثر: اثر محدود به عملیات ثبت‌شده؛ جزئیات باید در نتیجه درج شود.
- وضعیت: RUNNING

#### تکمیل ACT-20261218T070545Z-82EB0E
- زمان UTC: 2026-12-18T07:05:47Z
- وضعیت نهایی: FAILED
- نتیجه: درخواست مدل ناموفق: groq_HTTP_400 [request_id=req_01ma3zh5z8ebn9qzvzpt6bqrfb error_type=invalid_request_error error_code=tool_use_failed error_param=none hint=tool_call_schema stage=initial_or_non_tool_followup payload_bytes=29841 message_count=2 tool_count=1 last_role=user assistant_tool_calls=false tool_choice=auto model=openai_gpt-oss-120b]
- مدرک: گزارش خطا


### ACT-20261218-GROQ-TOOL-FALLBACK — پیش از اقدام
- زمان UTC: 2026-12-18T07:10:58.619Z
- عامل: ChatGPT / GitHub repository connector
- محرک: شکست آزمون عادی Bale BALE-E2E-20261218-04 با groq_HTTP_400، error_code=tool_use_failed، hint=tool_call_schema، stage=initial_or_non_tool_followup، tool_count=1؛ درخواست پیش از نخستین فراخوانی ابزار متوقف شد.
- هدف: رفع امن شکست اولیه فراخوانی ابزارهای صرفاً خواندنی با fallback محدود و قابل آزمون؛ حفظ fail-closed برای ابزارهای نوشتن/dispatch؛ جلوگیری از وابستگی غیرضروری درخواست‌های حسابرسی/گزارش به فراخوانی مدل.
- علت: کد فعلی فقط خطای tool_choice_conflict را fallback می‌کند؛ خطای tool_call_schema حتی در مرحله اولیه و با ابزار خواندنی fallback نمی‌شود. متن خام ارائه‌دهنده عمداً redacted است، بنابراین علت دقیق schema هنوز اثبات نشده و اصلاح باید محدود به مسیر safe read-only باشد.
- محدوده: scripts/control_center.py و tests/test_control_center_orchestration.py؛ سپس docs/STATE.md و docs/CURRENT_TASK.md و همین دفتر؛ branch مستقل و PR/CI. بدون تغییر Bale Gateway/Workflow، secrets، حساب، dispatch، PAPER یا سفارش.
- مجوز مالک: دستور صریح همین گفتگو برای رفع مشکلات بدون درخواست مجوزهای تکراری، با رعایت ضدفراموشی؛ محدوده محدود به اصلاح ایمن و آزمون‌پذیر مرکز فرماندهی.
- ریسک/کنترل: fallback فقط وقتی تمام tool schemas موجود در درخواست از allowlist خواندنی (search_repository/read_repo_file/get_workflow_status) باشند؛ هر schema شامل dispatch_approved_test یا ابزار ناشناخته fail-closed و بدون fallback می‌ماند. هیچ ابزار جدیدی به allowlist افزوده نمی‌شود.
- اسناد پنج‌گانه خوانده‌شده از main پیش از اقدام: PROJECT_CONTROL.md 859974771b564b1a43cc4ff8ad9dbe3c408b4d2a؛ PROJECT_PLAN.md 0040c81e7a76cd1f41e2256ca7704bf9481958c4؛ docs/STATE.md 767adc2663ae8ec5f79950fb1e12903f208eeccc؛ docs/PLAN.md 9380f16e3ef994a3fcbd9f6518d96da953349fc6؛ docs/CURRENT_TASK.md cfaa63041dd11365f2beafa01f287574f5f60af8.
- وضعیت پیش از اقدام: RUNNING؛ branch مستقل ایجاد شد؛ هنوز کد عملیاتی تغییر نکرده است.


#### نتیجه آزمون CI و PR برای ACT-20261218-GROQ-TOOL-FALLBACK
- PR #71 ایجاد شد: https://github.com/David212law/Price_bot/pull/71؛ branch: fix/groq-readonly-tool-fallback-20261218؛ PR در وضعیت OPEN و هنوز merge نشده است.
- CI run `50246106545`، job `154970029133`: conclusion=success؛ compile control-center و research modules موفق؛ تمام هفت suite اجرا شدند. suite orchestration تعداد 35 تست داشت و هر سه تست جدید (`test_initial_read_only_tool_schema_error_uses_zai_fallback`، `test_tool_schema_error_never_falls_back_when_dispatch_is_advertised`، `test_tool_schema_error_after_tool_call_does_not_use_read_only_fallback`) با نتیجه OK در log دیده شدند؛ مجموع تست‌های ثبت‌شده در هفت suite 93 است.
- نتیجه: PASSED_WITH_EVIDENCE برای تغییر محدود و regression/CI روی شاخه PR؛ هنوز رفع عملیاتی Bale ادعا نمی‌شود، زیرا PR merge نشده و fallback واقعی به Z.ai با API زنده آزمایش نشده است. متن خام خطای Groq همچنان redacted است و علت دقیق provider-side نامشخص می‌ماند.
- ایمنی: هیچ dispatch، workflow عملیاتی، Bale message، PAPER، سفارش، حساب یا secret اجرا/تغییر/خوانده نشد.
- اقدام بعدی: تکمیل PR طبق دروازه merge سند کنترل؛ سپس آزمون کنترل‌شده tool-schema fallback با مقصد Z.ai بدون اجرای tool و بعد E2E عادی Bale برای اثبات گزارش و read-back.


#### تأیید نهایی CI و ثبت پیش از ادغام PR #71
- CI run دوم روی head نهایی PR: run `50246230418`، job `154970435563`، conclusion=success؛ compile موفق و هفت suite با مجموع 93 تست نتیجه OK داشتند؛ هر سه regression جدید در log دیده شدند.
- read-back وضعیت PR: open، mergeable=true، head پیش از این ثبت `63ca743ba141dd67727aba8bcf6631557a78a0ce`؛ هیچ conflict گزارش نشده است.
- مجوز/محرک ادغام: دستور مستقیم مالک در این گفتگو برای حل مشکلات بدون درخواست مجوزهای تکراری؛ ادغام محدود به PR #71 پس از دو CI موفق و بدون تغییر مسیر Bale/معاملات.
- هدف ادغام: فعال‌کردن fallback امن در main تا آزمون‌های کنترل‌شده بعدی ممکن شوند.
- ریسک/کنترل: squash merge با expected head SHA؛ فقط PR #71. هیچ workflow dispatch، پیام Bale، PAPER، سفارش، secret یا حسابی اجرا/تغییر نمی‌شود.
- وضعیت پیش از ادغام: APPROVED/RUNNING؛ پنج سند مرجع main همین نوبت خوانده شدند: PROJECT_CONTROL.md 859974771b564b1a43cc4ff8ad9dbe3c408b4d2a؛ PROJECT_PLAN.md 0040c81e7a76cd1f41e2256ca7704bf9481958c4؛ docs/STATE.md 767adc2663ae8ec5f79950fb1e12903f208eeccc؛ docs/PLAN.md 9380f16e3ef994a3fcbd9f6518d96da953349fc6؛ docs/CURRENT_TASK.md cfaa63041dd11365f2beafa01f287574f5f60af8.


### ACT-20261218-ZAI-LIVE-TOOL-SCHEMA — پیش از اقدام
- زمان UTC: 2026-12-18T07:14:51.632Z
- عامل: ChatGPT / GitHub repository connector
- محرک: پس از ادغام PR #71 و موفقیت CI، نیاز به اثبات زنده سازگاری مقصد Z.ai با schema واقعی ابزار خواندنی کنترل‌سنتر؛ تست‌های PR فقط mock بودند.
- هدف: افزودن یک probe تشخیصی کنترل‌شده که خطای اولیه Groq از نوع tool_call_schema را شبیه‌سازی کند، سپس schema واقعی get_workflow_status را فقط به Z.ai ارسال کند و پاسخ tool_call را اعتبارسنجی کند، بدون اجرای ابزار.
- علت: جداسازی اثبات کد fallback از اثبات قابلیت provider مقصد؛ جلوگیری از ادعای رفع کامل Bale بر اساس mock/CI.
- محدوده: فقط افزودن مرحله به .github/workflows/groq_no_tools_check.yml؛ branch/PR/CI و یک اجرای workflow_dispatch تشخیصی پس از ادغام. هیچ workflow معاملاتی یا Bale poller تغییر نمی‌کند.
- مجوز مالک: دستور صریح همین گفتگو برای حل مشکلات بدون درخواست مجوزهای تکراری؛ آزمون صرفاً تشخیصی و read-only است.
- ریسک/کنترل: Groq error در حافظه process شبیه‌سازی می‌شود؛ هیچ درخواست به Groq برای اجرای ابزار فرستاده نمی‌شود؛ API واقعی فقط به Z.ai و با schema get_workflow_status فرستاده می‌شود؛ پاسخ tool_call فقط بررسی می‌شود و هرگز اجرا نمی‌شود. Nabeghe از این probe کنار گذاشته می‌شود تا مقصد Z.ai به‌طور مشخص سنجیده شود. هیچ dispatch، پیام Bale، PAPER، سفارش، حساب یا secret چاپ نمی‌شود.
- اسناد پنج‌گانه خوانده‌شده از main پیش از اقدام: PROJECT_CONTROL.md 859974771b564b1a43cc4ff8ad9dbe3c408b4d2a؛ PROJECT_PLAN.md 0040c81e7a76cd1f41e2256ca7704bf9481958c4؛ docs/STATE.md 17d009308dc69163931fc29f167be743882d9c3d؛ docs/PLAN.md 9380f16e3ef994a3fcbd9f6518d96da953349fc6؛ docs/CURRENT_TASK.md e813b8fa791c76df0e46f7d033122ed379f8a913.
- وضعیت پیش از اقدام: RUNNING؛ branch مستقل ایجاد شد؛ workflow عملیاتی هنوز تغییر نکرده است.


#### آماده‌سازی probe زنده Z.ai برای ACT-20261218-ZAI-LIVE-TOOL-SCHEMA
- تغییر: مرحله تشخیصی در .github/workflows/groq_no_tools_check.yml اضافه شد؛ خطای اولیه Groq فقط در حافظه process شبیه‌سازی می‌شود و schema واقعی get_workflow_status به Z.ai فرستاده می‌شود.
- آزمون فقط پاسخ tool_calls و آرگومان bale_chat.yml را اعتبارسنجی می‌کند؛ اجرای ابزار و dispatch ممنوع است. Nabeghe از این probe کنار گذاشته می‌شود تا Z.ai به‌طور مشخص سنجیده شود.
- فایل گزارش probe به artifact workflow افزوده شد؛ هیچ credential یا متن حساس در گزارش چاپ نمی‌شود.
- وضعیت: RUNNING؛ branch test/zai-readonly-tool-schema-fallback-20261218؛ PR هنوز ایجاد نشده و CI/live probe هنوز انجام نشده است.


#### نتیجه CI و پیش از ادغام PR #72
- PR #72: https://github.com/David212law/Price_bot/pull/72؛ تغییرات محدود به workflow تشخیصی Groq/Z.ai، trigger مسیر CI و اسناد وضعیت/دفتر است.
- CI run 50246698947 / job 154971945754: conclusion=success؛ compile موفق و هفت suite مجموعاً 93 تست را با نتیجه OK اجرا کردند.
- Read-back PR: open، mergeable=true؛ head cf5c6fb0bbc0835955317fd00c094d318317cf6b.
- مجوز/محرک ادغام: دستور مستقیم مالک برای تکمیل رفع مشکل بدون درخواست مجوزهای تکراری؛ ادغام محدود به probe provider read-only پس از CI موفق.
- کنترل ریسک: probe پس از ادغام فقط خطای Groq را در process شبیه‌سازی و schema get_workflow_status را به Z.ai می‌فرستد؛ tool_call فقط بررسی می‌شود؛ tool اجرا نمی‌شود و هیچ workflow dispatch، پیام Bale، PAPER یا سفارش انجام نمی‌شود.
- وضعیت پیش از ادغام: APPROVED/RUNNING؛ پنج سند مرجع main همین نوبت خوانده شدند: PROJECT_CONTROL.md 859974771b564b1a43cc4ff8ad9dbe3c408b4d2a؛ PROJECT_PLAN.md 0040c81e7a76cd1f41e2256ca7704bf9481958c4؛ docs/STATE.md 17d009308dc69163931fc29f167be743882d9c3d؛ docs/PLAN.md 9380f16e3ef994a3fcbd9f6518d96da953349fc6؛ docs/CURRENT_TASK.md e813b8fa791c76df0e46f7d033122ed379f8a913.


#### نتیجه اجرای زنده probe برای ACT-20261218-ZAI-LIVE-TOOL-SCHEMA
- PR #72 با squash در main ادغام شد: merge commit 34598342927be42b6a757dee93a73edb0febceed؛ CI run 50246698947 / job 154971945754 موفق، 7 suite و 93 تست PASS.
- Push-triggered diagnostic run 50246827213 / job 154972367119: دو درخواست Groq no-tools PASS؛ tool-call/follow-up از مسیر production fallback با Groq PASS؛ مرحله probe schema به علت پاسخ HTTP 429 موقت از Z.ai شکست خورد. خطا: zhipu_TEMPORARY_HTTP_429.
- Probe هیچ ابزار را اجرا نکرد و هیچ workflow dispatch انجام نشد؛ tool schema فقط برای ارسال به provider بود. هیچ Bale message، PAPER یا سفارش انجام نشد. artifact run 17204119993 ایجاد شد.
- نتیجه ACT: PARTIAL / FAILED برای اثبات زنده مقصد Z.ai؛ کد fallback و mock CI تأیید شده‌اند، اما سرویس مقصد به‌علت rate limit پاسخ نداد. علت دقیق 429 (quota یا rate limit موقت) از metadata موجود قابل تفکیک نیست.
- اقدام بعدی: retry محدود با backoff برای HTTP 429 در call_zhipu، تست mock تعداد دفعات retry و سپس اجرای مجدد probe زنده؛ در صورت تداوم 429، fallback زنده تا رفع محدودیت provider OPEN می‌ماند.


### ACT-20261218-ZAI-429-RETRY — پیش از اقدام
- زمان UTC: 2026-12-18T07:18:08.987Z
- عامل: ChatGPT / GitHub repository connector
- محرک: probe زنده پس از PR #72 نشان داد fallback به Z.ai با HTTP 429 موقت شکست می‌خورد؛ Groq no-tools و tool-call/follow-up در همان run موفق بودند.
- هدف: افزودن retry محدود و backoff کوتاه فقط برای پاسخ HTTP 429 در Z.ai، با سقف تلاش مشخص؛ حفظ fail-closed پس از اتمام retry و جلوگیری از حلقه یا retry نامحدود.
- علت: call_zhipu در حال حاضر یک بار تلاش می‌کند و خطای 429 را بدون انتظار مجدد برمی‌گرداند؛ CI mock مسیر fallback را پوشش می‌دهد اما رفتار rate-limit مقصد را مدیریت نمی‌کند.
- محدوده: scripts/control_center.py و tests/test_control_center_orchestration.py؛ docs/STATE.md، docs/CURRENT_TASK.md و action ledger؛ branch/PR/CI. سپس اجرای مجدد probe provider موجود. هیچ Bale Gateway/Workflow عملیاتی، secrets، حساب، dispatch، PAPER یا سفارش تغییر/اجرا نمی‌شود.
- مجوز مالک: دستور صریح همین گفتگو برای رفع مشکلات بدون درخواست مجوزهای تکراری؛ محدود به retry ایمن provider و آزمون‌های آن.
- ریسک/کنترل: حداکثر دو retry اضافی با تأخیرهای کوتاه و ثابت فقط برای zhipu_TEMPORARY_HTTP_429؛ خطاهای دیگر و پس از اتمام retry fail-closed باقی می‌مانند. هیچ متن خام خطا یا credential ثبت نمی‌شود.
- اسناد پنج‌گانه خوانده‌شده از main پیش از اقدام: PROJECT_CONTROL.md 859974771b564b1a43cc4ff8ad9dbe3c408b4d2a؛ PROJECT_PLAN.md 0040c81e7a76cd1f41e2256ca7704bf9481958c4؛ docs/STATE.md 2e464735f77543a5b77b8e9a1870d529dea22a44؛ docs/PLAN.md 9380f16e3ef994a3fcbd9f6518d96da953349fc6؛ docs/CURRENT_TASK.md 6dbc099d45abd8d0d2b6aa7566f0678ecf1d2e20.
- وضعیت پیش از اقدام: RUNNING؛ branch مستقل ایجاد شد؛ کد main دست‌نخورده است.


#### اجرای اصلاح retry محدود Z.ai برای ACT-20261218-ZAI-429-RETRY
- scripts/control_center.py: call_zhipu اکنون فقط برای zhipu_TEMPORARY_HTTP_429 حداکثر دو retry اضافی با backoff ثابت 2 و 4 ثانیه انجام می‌دهد؛ پس از سه تلاش کل، خطا همچنان fail-closed بالا می‌رود. سایر خطاها retry نمی‌شوند.
- tests/test_control_center_orchestration.py: دو regression جدید، موفقیت پس از یک 429 و توقف دقیق پس از سه تلاش/دو sleep را پوشش می‌دهند.
- وضعیت: کد و تست در branch fix/zai-fallback-429-retry-20261218 ثبت شد؛ PR/CI در انتظار؛ هیچ درخواست زنده/provider یا ابزار معاملاتی در این مرحله اجرا نشد.


#### نتیجه CI و پیش از ادغام PR #73
- PR #73 در وضعیت OPEN و mergeable=true؛ branch fix/zai-fallback-429-retry-20261218؛ head پیش از ثبت: 4d681c91e7f81a18f8b3430feeaeea791f42b69b.
- CI run 50247072763 / job 154973165682: conclusion=success؛ compile control-center و research modules موفق؛ هفت suite مجموعاً 95 تست را با نتیجه OK اجرا کردند. suite orchestration تعداد 37 تست داشت و هر دو تست جدید retry 429 در log اجرا شدند.
- تغییر محدود: call_zhipu فقط برای HTTP 429 حداکثر دو retry اضافی با backoff 2/4 ثانیه انجام می‌دهد؛ پس از سه تلاش کل fail-closed باقی می‌ماند.
- مجوز/محرک ادغام: دستور مستقیم مالک برای تکمیل رفع مشکل بدون درخواست مجوزهای تکراری؛ ادغام محدود به PR #73 پس از CI موفق.
- ریسک/کنترل: squash merge با expected head SHA؛ هیچ workflow dispatch، پیام Bale، PAPER، سفارش، secret یا حسابی اجرا/تغییر نمی‌شود.
- پنج سند مرجع main همین نوبت خوانده شدند: PROJECT_CONTROL.md 859974771b564b1a43cc4ff8ad9dbe3c408b4d2a؛ PROJECT_PLAN.md 0040c81e7a76cd1f41e2256ca7704bf9481958c4؛ docs/STATE.md 2e464735f77543a5b77b8e9a1870d529dea22a44؛ docs/PLAN.md 9380f16e3ef994a3fcbd9f6518d96da953349fc6؛ docs/CURRENT_TASK.md 6dbc099d45abd8d0d2b6aa7566f0678ecf1d2e20.


### ACT-20261218-PROVIDER-DIAGNOSTIC-TRIGGER — پیش از اقدام
- زمان UTC: 2026-12-18T07:20:15.298Z
- عامل: ChatGPT / GitHub repository connector
- محرک: PR #73 retry محدود HTTP 429 را در main ادغام کرد؛ برای آزمون زنده مجدد، workflow تشخیصی Groq/Z.ai فقط روی push تغییر خود workflow یا workflow_dispatch اجرا می‌شود و تغییر کد کنترل‌سنتر آن را خودکار فعال نمی‌کند.
- هدف: افزودن scripts/control_center.py به push path filter workflow تشخیصی تا تغییرات آینده در منطق provider/fallback به‌طور خودکار با probe سازگاری زنده (بدون اجرای tool) بررسی شوند؛ این تغییر یک‌بار نیز probe فعلی را پس از ادغام فعال می‌کند.
- علت: اثبات عملی retry تازه پس از ادغام PR #73، بدون دستکاری یا dispatch دستی workflowهای دیگر.
- محدوده: فقط .github/workflows/groq_no_tools_check.yml و اسناد وضعیت/دفتر؛ branch/PR/CI. هیچ Bale Gateway/Workflow، workflow معاملاتی، secret، حساب، dispatch PAPER یا سفارش تغییر/اجرا نمی‌شود.
- مجوز مالک: دستور صریح همین گفتگو برای حل مشکلات بدون درخواست مجوزهای تکراری؛ تغییر محدود به trigger آزمون provider سازگار با مسیر کد.
- ریسک/کنترل: اجرای خودکار فقط روی تغییر control_center.py در main؛ probe هیچ ابزار واقعی را اجرا نمی‌کند، فقط schema خواندنی را به provider می‌فرستد و tool_call را اعتبارسنجی می‌کند؛ هیچ dispatch یا سفارش انجام نمی‌شود.
- اسناد پنج‌گانه خوانده‌شده از main پیش از اقدام: PROJECT_CONTROL.md 859974771b564b1a43cc4ff8ad9dbe3c408b4d2a؛ PROJECT_PLAN.md 0040c81e7a76cd1f41e2256ca7704bf9481958c4؛ docs/STATE.md 60fc87e156813468cf6acd968c2aaa399ec4a1ac؛ docs/PLAN.md 9380f16e3ef994a3fcbd9f6518d96da953349fc6؛ docs/CURRENT_TASK.md 095fc45fa494c2f5b271094a2be765e2c97fb50f.
- وضعیت پیش از اقدام: RUNNING؛ branch مستقل ایجاد شد؛ workflow main دست‌نخورده است.


#### نتیجه PR #73 و trigger probe زنده بعدی
- PR #73 با squash در main ادغام شد: merge commit afdd72fb62adbaafd24df2c40691c107ddc0df2a؛ CI run 50247072763 / job 154973165682 موفق؛ 7 suite و 95 تست PASS، شامل دو regression retry.
- تغییر عملیاتی: call_zhipu برای zhipu_TEMPORARY_HTTP_429 حداکثر دو retry اضافی با backoff 2 و 4 ثانیه دارد؛ سایر خطاها retry نمی‌شوند؛ پس از سه تلاش کل fail-closed باقی می‌ماند.
- PR جدید trigger provider diagnostic در حال آماده‌سازی است تا push تغییر scripts/control_center.py به‌صورت خودکار workflow groq_no_tools_check را اجرا کند و retry تازه را بدون dispatch دستی آزمایش کند.


#### نتیجه CI و پیش از ادغام PR #74
- PR #74: https://github.com/David212law/Price_bot/pull/74؛ head fecdbc304e85928b473f2151dc2abd5ac460588a؛ open و mergeable=true.
- CI run 50247355027 / job 154974072950: conclusion=success؛ compile control-center/research و هفت suite تست موفق شدند.
- تغییر محدود: push path filter در groq_no_tools_check.yml اکنون scripts/control_center.py را نیز دنبال می‌کند؛ در نتیجه merge این PR یک probe live جدید را فعال می‌کند و تغییرات بعدی provider logic نیز تست می‌شوند.
- مجوز/محرک ادغام: دستور مستقیم مالک برای تکمیل رفع مشکل بدون درخواست مجوزهای تکراری؛ ادغام محدود به trigger آزمون read-only provider پس از CI موفق.
- کنترل ریسک: probe فقط schema خواندنی get_workflow_status را به Z.ai می‌فرستد؛ پاسخ tool_call اعتبارسنجی می‌شود، اما tool اجرا نمی‌شود؛ هیچ dispatch، پیام Bale، PAPER یا سفارش انجام نمی‌شود.
- پنج سند مرجع main همین نوبت خوانده شدند: PROJECT_CONTROL.md 859974771b564b1a43cc4ff8ad9dbe3c408b4d2a؛ PROJECT_PLAN.md 0040c81e7a76cd1f41e2256ca7704bf9481958c4؛ docs/STATE.md 60fc87e156813468cf6acd968c2aaa399ec4a1ac؛ docs/PLAN.md 9380f16e3ef994a3fcbd9f6518d96da953349fc6؛ docs/CURRENT_TASK.md 095fc45fa494c2f5b271094a2be765e2c97fb50f.


#### نتیجه اجرای مجدد probe پس از PR #73 و #74
- PR #74 با squash در main ادغام شد: merge commit fb3f22903bcf961cd022e0cae12a022532ea817c؛ CI run 50247355027 موفق.
- Push-triggered diagnostic run 50247473413 / job 154974467008: no-tools Groq و tool-call/follow-up Groq هر دو PASS؛ probe Z.ai پس از اجرای retry محدود با zhipu_NETWORK_ERROR شکست خورد. خطا پس از انتظار/تلاش مجدد شبکه بود؛ raw response/credential ثبت نشد.
- هیچ tool اجرا نشد، هیچ workflow dispatch انجام نشد؛ هیچ Bale message، PAPER یا سفارش انجام نشد. artifact run 17204827330 ثبت شد.
- نتیجه: retry bounded از نظر unit tests PASS است اما Z.ai provider-side live path هنوز FAIL/OPEN است. این نشان می‌دهد fallback به سرویس ناپایدار نباید تنها مسیر گزارش‌دهی Bale باشد.
- اقدام بعدی: deterministic read-only audit/report path در scripts/control_center.py بساز تا درخواست‌های حسابرسی/گزارش مشخص‌شده مستقیماً از GitHub read-only داده جمع کنند، pre/post action ledger بنویسند و گزارش ذخیره کنند، بدون درخواست tool-call از مدل؛ سپس E2E عادی Bale را تست کن.


### ACT-20261218-DETERMINISTIC-READONLY-AUDIT — پیش از اقدام
- زمان UTC: 2026-12-18T07:24:31.917Z
- عامل: ChatGPT / GitHub repository connector
- محرک: BALE-E2E-20261218-04 پیش از نخستین tool call به‌علت Groq tool_call_schema شکست خورد؛ probe جایگزین Z.ai نیز با HTTP 429 و سپس zhipu_NETWORK_ERROR مواجه شد، بنابراین مسیر مدل‌محور برای حسابرسی/گزارش قابل اتکا نیست.
- هدف: ایجاد مسیر deterministic برای درخواست‌های مشخص read-only که هم‌زمان گزارش و دفتر را می‌خواهند؛ خواندن پنج سند، وضعیت health/Gateway، آخرین schedule run و ledger؛ ثبت pre/post action و ذخیره گزارش بدون فراخوانی LLM یا tool schema.
- علت: حذف وابستگی وظایف ساده حسابرسی به تولید tool-call توسط مدل و جلوگیری از شکست کامل report persistence به‌خاطر provider.
- محدوده: scripts/control_center.py و tests/test_control_center_orchestration.py؛ سپس docs/STATE.md، docs/CURRENT_TASK.md و action ledger؛ branch/PR/CI. فقط مسیر read-only audit/report با مسیرهای فایل ثابت و GitHub GET؛ نوشتن محدود به ledger و گزارش داخلی موجود.
- مجوز مالک: دستور صریح همین گفتگو برای حل مشکلات بدون درخواست مجوزهای تکراری؛ محدوده محدود به مسیر حسابرسی/گزارش داخلی، بدون تغییر workflow معاملاتی.
- ریسک/کنترل: فقط زمانی فعال شود که درخواست صریحاً read-only، report و ledger را با هم بخواهد؛ مسیرهای ثابت و غیرحساس؛ هر خطای سند/دفتر/GitHub باعث FAILED و توقف؛ فقط status read، هیچ dispatch، PAPER، order، account یا secret.
- اسناد پنج‌گانه خوانده‌شده از main پیش از اقدام: PROJECT_CONTROL.md 859974771b564b1a43cc4ff8ad9dbe3c408b4d2a؛ PROJECT_PLAN.md 0040c81e7a76cd1f41e2256ca7704bf9481958c4؛ docs/STATE.md 60fc87e156813468cf6acd968c2aaa399ec4a1ac؛ docs/PLAN.md 9380f16e3ef994a3fcbd9f6518d96da953349fc6؛ docs/CURRENT_TASK.md a3965320611cd9aec75b52de781a3f462e4d18fd.
- وضعیت پیش از اقدام: RUNNING؛ branch مستقل ایجاد شد؛ main دست‌نخورده است.


#### اجرای مسیر deterministic read-only audit/report برای ACT-20261218-DETERMINISTIC-READONLY-AUDIT
- scripts/control_center.py: مسیر صریحی اضافه شد که فقط وقتی درخواست هم‌زمان read-only، report و ledger را می‌خواهد فعال می‌شود؛ پیش از هر GitHub GET پنج سند دوباره validate می‌شوند؛ مسیرهای فایل ثابت‌اند.
- داده‌های خوانده‌شده: پنج سند مرجع، bale_chat.yml، health_monitor.py، bale_gateway.py، reports/control_center/health_state.json، .bale_state.json، انتهای action_ledger.md و آخرین run با event=schedule.
- get_workflow_status اکنون فیلتر event اختیاری schedule/workflow_dispatch/push دارد؛ event ناشناخته رد می‌شود.
- مسیر قبل از هر خواندن یک pre-action ledger ثبت می‌کند و پس از موفقیت/شکست آن را تکمیل می‌کند؛ analyze سپس save_report موجود را اجرا می‌کند. مسیر هیچ LLM/tool-call، dispatch، PAPER یا سفارش ندارد.
- تست‌های جدید: route deterministic، guard تشخیص intent، event=schedule و رد event نامعتبر؛ وضعیت در انتظار CI.


#### نتیجه CI و پیش از ادغام PR #75
- PR #75: https://github.com/David212law/Price_bot/pull/75؛ head 7b11b101d285880cf46c210f89d85dac1e215a31؛ open و mergeable=true.
- CI run 50248032865 / job 154976314365: conclusion=success؛ compile control-center/research موفق؛ هفت suite مجموعاً 99 تست را با نتیجه OK اجرا کردند. suite orchestration تعداد 41 تست داشت و هر چهار regression جدید (deterministic audit route, intent gate, schedule filter, invalid event rejection) در log اجرا شدند.
- مسیر جدید فقط برای درخواست‌های هم‌زمان read-only/report/ledger فعال می‌شود؛ پنج سند پیش از هر GitHub GET validate می‌شوند؛ فایل‌ها ثابت و غیرحساس‌اند؛ schedule query از event=schedule استفاده می‌کند.
- مجوز/محرک ادغام: دستور مستقیم مالک برای تکمیل رفع مشکل بدون درخواست مجوزهای تکراری؛ ادغام محدود به مسیر گزارش/دفتر read-only پس از CI موفق.
- ریسک/کنترل: squash merge با expected head SHA؛ نوشتن فقط ledger و گزارش داخلی؛ هیچ dispatch، PAPER، سفارش، حساب یا secret.
- پنج سند مرجع main همین نوبت خوانده شدند: PROJECT_CONTROL.md 859974771b564b1a43cc4ff8ad9dbe3c408b4d2a؛ PROJECT_PLAN.md 0040c81e7a76cd1f41e2256ca7704bf9481958c4؛ docs/STATE.md 60fc87e156813468cf6acd968c2aaa399ec4a1ac؛ docs/PLAN.md 9380f16e3ef994a3fcbd9f6518d96da953349fc6؛ docs/CURRENT_TASK.md a3965320611cd9aec75b52de781a3f462e4d18fd.


### ACT-20261218-PERSIST-CONTROL-CENTER-REPORTS — پیش از اقدام
- زمان UTC: 2026-12-18T07:27:51.991Z
- عامل: ChatGPT / GitHub repository connector
- محرک: بازبینی read-back مسیر deterministic audit نشان داد save_report فایل reports/control_center/<timestamp>_price_bot.md را در workspace می‌نویسد، اما مرحله commit در .github/workflows/bale_chat.yml فقط action_ledger.md و health_state.json را stage می‌کند؛ فایل گزارش در main ذخیره نمی‌شود.
- هدف: اطمینان از stage/commit شدن گزارش‌های markdown تولیدشده در reports/control_center همراه ledger؛ افزودن read-back محلی پس از write و regression test برای workflow persistence.
- علت: بدون این اصلاح، Bale ممکن است REPORT_PATH را چاپ کند ولی فایل گزارش پس از workflow در main موجود نباشد؛ آزمون E2E گزارش/ledger کامل نخواهد بود.
- محدوده: .github/workflows/bale_chat.yml، scripts/control_center.py، tests/test_health_monitor.py و docs/STATE.md/CURRENT_TASK.md/action_ledger؛ branch/PR/CI. فقط گزارش داخلی و state، بدون تغییر مسیر معاملاتی.
- مجوز مالک: دستور صریح همین گفتگو برای رفع مشکلات بدون درخواست مجوزهای تکراری؛ تغییر محدود به ذخیره و read-back گزارش داخلی.
- ریسک/کنترل: فقط reports/control_center/ stage می‌شود؛ هیچ فایل secret یا account در آن قرار ندارد؛ read-back باید exact content match باشد؛ workflow commit همچنان [skip ci] و فقط روی موجودی گزارش/ledger انجام می‌شود.
- اسناد پنج‌گانه خوانده‌شده از main پیش از اقدام: PROJECT_CONTROL.md 859974771b564b1a43cc4ff8ad9dbe3c408b4d2a؛ PROJECT_PLAN.md 0040c81e7a76cd1f41e2256ca7704bf9481958c4؛ docs/STATE.md 60fc87e156813468cf6acd968c2aaa399ec4a1ac؛ docs/PLAN.md 9380f16e3ef994a3fcbd9f6518d96da953349fc6؛ docs/CURRENT_TASK.md ff84945629e21d1ddc99f56e68faaa5087ec4bac.
- وضعیت پیش از اقدام: RUNNING؛ branch مستقل ایجاد شد؛ main دست‌نخورده است.


#### تکمیل ACT-20261218-PERSIST-CONTROL-CENTER-REPORTS — اصلاح و آزمون
- .github/workflows/bale_chat.yml: دستور git add اکنون کل reports/control_center/ را stage می‌کند، نه فقط health_state.json و action_ledger.md؛ فایل گزارش Markdown نیز همراه ledger در commit [skip ci] ذخیره می‌شود.
- scripts/control_center.py: save_report پس از write، همان فایل را دوباره می‌خواند، exact content match را الزام می‌کند و REPORT_CHARS/REPORT_SHA256 را چاپ و در post-action ثبت می‌کند.
- tests/test_health_monitor.py: regression برای stage شدن reports/control_center/ در workflow.
- tests/test_control_center_orchestration.py: regression برای read-back دقیق فایل گزارش و checksum.
- وضعیت: پیاده‌سازی در branch fix/persist-control-center-reports-20261218؛ PR/CI در انتظار؛ هیچ پیام Bale یا عملیات معاملاتی اجرا نشده است.


#### تکمیل جزئی CI برای ACT-20261218-PERSIST-CONTROL-CENTER-REPORTS
- CI run 50248461562 / job 154977752442 شکست خورد؛ compileها و suiteهای دیگر موفق بودند؛ خطای تنها تست جدید test_bale_workflow_persists_all_control_center_reports بود: NameError به‌علت استفاده از ROOT تعریف‌نشده در tests/test_health_monitor.py.
- اصلاح: تست اکنون مسیر مخزن را از pathlib.Path(__file__).resolve().parents[1] می‌سازد؛ هیچ کد production به‌علت این شکست تغییر نکرد.
- وضعیت: در انتظار CI مجدد؛ تست save_report read-back موفق بود.


#### نتیجه CI و پیش از ادغام PR #76
- PR #76: https://github.com/David212law/Price_bot/pull/76؛ head 31e5dd8513a098a186b18cc15ee7de86c849e7e1؛ open و mergeable=true.
- CI run 50248592503 / job 154978190736: conclusion=success؛ compile control-center/research موفق؛ هفت suite مجموعاً 101 تست را با نتیجه OK اجرا کردند. suite orchestration تعداد 42 تست داشت؛ test_save_report_reads_back_exact_written_content PASS و suite health تعداد 11 تست داشت؛ test_bale_workflow_persists_all_control_center_reports PASS.
- تغییرات: workflow کل reports/control_center/ را stage می‌کند؛ save_report پس از write، exact read-back و SHA-256/char count را ثبت می‌کند.
- مجوز/محرک ادغام: دستور مستقیم مالک برای تکمیل رفع مشکل بدون درخواست مجوزهای تکراری؛ ادغام محدود به persistence گزارش/دفتر پس از CI موفق.
- کنترل ریسک: squash merge با expected head SHA؛ فقط گزارش داخلی/ledger stage می‌شود؛ هیچ dispatch، PAPER، سفارش، حساب یا secret.
- پنج سند مرجع main همین نوبت خوانده شدند: PROJECT_CONTROL.md 859974771b564b1a43cc4ff8ad9dbe3c408b4d2a؛ PROJECT_PLAN.md 0040c81e7a76cd1f41e2256ca7704bf9481958c4؛ docs/STATE.md 60fc87e156813468cf6acd968c2aaa399ec4a1ac؛ docs/PLAN.md 9380f16e3ef994a3fcbd9f6518d96da953349fc6؛ docs/CURRENT_TASK.md ff84945629e21d1ddc99f56e68faaa5087ec4bac.


#### تکمیل ACT-20261218-DETERMINISTIC-READONLY-AUDIT و ACT-20261218-PERSIST-CONTROL-CENTER-REPORTS
- PR #75 با squash در main ادغام شد: c0875e18a47a8e4ab9223745081bf9b2d04d800c؛ CI run 50248032865 / job 154976314365 موفق؛ 7 suite و 99 تست PASS.
- PR #76 با squash در main ادغام شد: f37ab7cf972747421c26335278b56048581924c0؛ CI run 50248592503 / job 154978190736 موفق؛ 7 suite و 101 تست PASS.
- Read-back main: scripts/control_center.py blob 6d5cff49e0ed07c09166c902e37567274afd28d0 شامل deterministic audit, schedule event filter و report read-back؛ .github/workflows/bale_chat.yml blob 85210f590413d0edd2f3bad12ae502bb53d2eb72 شامل git add reports/control_center/؛ tests/test_control_center_orchestration.py blob 55a1e4c43e9a5f971a3d4f25dd36a7a4a1da5c94؛ tests/test_health_monitor.py blob d7a9190d6f83c5c5cb44ad387850fda2d2655807.
- اسناد STATE و CURRENT_TASK در main همگام شدند؛ STATE حداکثر 50 خط باقی ماند. هیچ workflow معاملاتی، Gateway routing، secret، account، PAPER یا سفارش تغییر/اجرا نشد.
- محدودیت E2E: پس از merge هنوز پیام عادی جدید Bale برای اجرای مسیر deterministic دریافت نشده؛ `[READ_ONLY_CONTENT]` مسیر report/ledger را عمداً اجرا نمی‌کند. اولین پیام عادی بعدی باید REPORT_PATH/sha256 و فایل report و ledger را از main تأیید کند.
- Z.ai live fallback: run 50246827213 با HTTP 429 و run 50247473413 پس از retry با zhipu_NETWORK_ERROR شکست خورد؛ provider live instability OPEN باقی است؛ deterministic audit مسیر گزارش را از این وابستگی جدا می‌کند.

### ACT-20261218T084836Z-908E87 — پیش از اقدام
- زمان UTC: 20261218T084836Z
- عامل: central_manager
- اقدام: deterministic_read_only_audit
- هدف/علت: جمع‌آوری مستقیم شواهد read-only برای درخواست گزارش/دفتر؛ بدون وابستگی به tool-call مدل.
- مجوز: درخواست صریح مالک برای حسابرسی و گزارش؛ فقط GitHub GET و ثبت داخلی گزارش/دفتر
- محدوده: پنج سند، health/Gateway state، Bale workflow، ledger
- ریسک/اثر: اثر محدود به عملیات ثبت‌شده؛ جزئیات باید در نتیجه درج شود.
- وضعیت: RUNNING

#### تکمیل ACT-20261218T084836Z-908E87
- زمان UTC: 2026-12-18T08:48:38Z
- وضعیت نهایی: PASSED_WITH_EVIDENCE
- نتیجه: حسابرسی read-only با GitHub GET تکمیل شد؛ پنج سند، Health Monitor، Gateway، schedule و ledger خوانده شدند.
- مدرک: گزارش مرکز فرماندهی؛ شناسه دفتر پیش از اقدام: ACT-20261218-PERSIST-CONTROL-CENTER-REPORTS

### ACT-20261218T084838Z-E3F687 — پیش از اقدام
- زمان UTC: 20261218T084838Z
- عامل: central_manager
- اقدام: save_manager_report
- هدف/علت: ذخیره نتیجه درخواست و خروجی ابزارها برای امکان بررسی مالک.
- مجوز: درخواست مالک؛ فقط گزارش داخلی، بدون تغییر مسیر معاملاتی
- محدوده: reports/control_center
- ریسک/اثر: اثر محدود به عملیات ثبت‌شده؛ جزئیات باید در نتیجه درج شود.
- وضعیت: RUNNING

#### تکمیل ACT-20261218T084838Z-E3F687
- زمان UTC: 2026-12-18T08:48:38Z
- وضعیت نهایی: PASSED_WITH_EVIDENCE
- نتیجه: گزارش درخواست ذخیره و read-back شد؛ chars=3938; sha256=2f7d3e7f9718b50788e2c1713135a12c431257177ae431271fb66dab8dfa3111
- مدرک: reports/control_center/20261218T084838Z_price_bot.md


### ACT-20261218T-VERIFY-E2E05 — پیش از اقدام
- زمان UTC: 2026-12-18
- عامل: ChatGPT / GitHub repository connector
- محرک: دریافت خروجی BALE-E2E-20261218-05 و نیاز به راستی‌آزمایی مستقل و بستن وضعیت جاری ضدفراموشی.
- هدف: تطبیق گزارش ذخیره‌شده، دفتر اقدامات، پنج سند مرجع و وضعیت Gateway با شواهد مستقیم main؛ همگام‌سازی صرفاً اسناد وضعیت پس از تأیید.
- علت: CURRENT_TASK هنوز E2E عادی پس از PR #76 را باز نشان می‌دهد، در حالی که پیام عادی جدید Bale خروجی آزمون ارائه کرده است.
- محدوده: خواندن پنج سند از main، گزارش E2E، action ledger، .bale_state.json؛ سپس فقط docs/STATE.md و docs/CURRENT_TASK.md و تکمیل همین رکورد.
- مجوز مالک: درخواست مستقیم آزمون نهایی و قیود صریح عدم تغییر کد/Workflow، Secret، حساب و تنظیم معاملاتی؛ هیچ موردی از این محدوده‌ها تغییر نمی‌کند.
- ریسک/اثر: فقط مستندات وضعیت و دفتر ممیزی؛ بدون اجرای workflow، dispatch، PAPER، سفارش یا عملیات صرافی.
- شواهد پیش از اقدام: پنج سند مرجع از main خوانده شدند؛ گزارش reports/control_center/20261218T084838Z_price_bot.md موجود و 3938 کاراکتر؛ ledger دارای دو رکورد ACT-20261218T084836Z-908E87 و ACT-20261218T084838Z-E3F687 با وضعیت PASSED_WITH_EVIDENCE؛ .bale_state.json دارای update_id=65، message_id=2071، status=completed، offset=66 و processed_at_utc=2026-12-18T08:48:40+00:00.
- یافته احتیاطی: گزارش audit در 08:48:38Z offset=65 را ثبت کرده و Gateway state در 08:48:40Z به offset=66 رسیده؛ اختلاف دو ثانیه‌ای با پردازش پیام همان آزمون سازگار است و نباید به‌عنوان خطا گزارش شود.
- وضعیت نهایی: PASSED_WITH_EVIDENCE
- نتیجه: گزارش و ledger از main به‌طور مستقل read-back شدند؛ .bale_state.json با update_id=65/message_id=2071/status=completed/offset=66 تأیید شد. اختلاف offset گزارش (65 در 08:48:38Z) با state نهایی (66 در 08:48:40Z) با تقدم خواندن audit بر ذخیره state پس از پردازش پیام سازگار است. docs/STATE.md و docs/CURRENT_TASK.md با شواهد آزمون همگام شدند.
- تغییرات مستنداتی: docs/STATE.md commit `d344e2238af51002812efa8208755172ce4e322c`؛ docs/CURRENT_TASK.md commit `66b80b6ba8cebfd5ccdd301c6dbe4b49d79a6125`؛ این رکورد دفتر نیز پس از تکمیل به‌روزرسانی شد.
- محدودیت باز: آخرین schedule run گزارش‌شده `50221023235` success است، اما فهرست کامل runهای schedule پس از آن در این بررسی در دسترس نبود؛ بنابراین «آخرین اجرا» فقط در محدوده داده بازگشتی deterministic audit تأیید شده است. Z.ai live fallback همچنان OPEN است.


### ACT-20261218-ANTIFORGET-ENTRYPOINT-GUARD — پیش از اقدام
- زمان UTC: 2026-12-18T09:02:51.721Z
- عامل: ChatGPT / GitHub repository connector
- محرک: دستور مستقیم مالک برای تکمیل ممیزی جامع ضدفراموشی ChatGPT، Bale، زمان‌بندی‌ها و GitHub Workflows، بدون درخواست مجوزهای تکراری؛ ممیزی main یک شکاف مشخص در ورودی مستقیم Bale پیدا کرد.
- هدف: بستن مسیر اجرای مستقیم Gateway بدون مطالعه پنج سند؛ تقویت دستورالعمل عامل‌های کدنویسی و ChatGPT؛ افزودن آزمون regression برای fail-closed بودن Gateway؛ همگام‌سازی اسناد وضعیت و ثبت شواهد زمان‌بندی.
- علت: scripts/bale_gateway.py در main پیش از getUpdates تابع مشترک read_required_project_documents را فراخوانی نمی‌کند؛ اجرای مستقیم آن می‌تواند گیت مستندشده در docs/PLAN.md را دور بزند.
- محدوده: branch fix/anti-forgetting-entrypoint-guard-20261218؛ scripts/bale_gateway.py، tests/test_bale_gateway.py، AGENTS.md، .github/copilot-instructions.md، docs/PLAN.md، docs/STATE.md، docs/CURRENT_TASK.md و همین دفتر؛ CI و PR. بدون تغییر main مستقیم.
- مجوز مالک: دستور صریح جاری مالک برای تکمیل ممیزی و اصلاحات ضدفراموشی بدون توقف و درخواست مجوزهای تکراری؛ محدود به همین موضوع.
- ریسک/کنترل: فقط گیت مطالعه اسناد و دستورالعمل عامل‌ها؛ هیچ Secret/API key خوانده یا چاپ نمی‌شود؛ هیچ workflow زمان‌بندی‌شده/معاملاتی dispatch یا تغییر نمی‌کند؛ هیچ PAPER run، سفارش، حساب صرافی یا credential اجرا/تغییر نمی‌شود؛ merge فقط پس از CI و تطبیق دقیق محدوده تغییرات.
- اسناد پنج‌گانه مستقیماً از main و پیش از اقدام خوانده شدند: PROJECT_CONTROL.md sha=859974771b564b1a43cc4ff8ad9dbe3c408b4d2a chars=143482؛ PROJECT_PLAN.md sha=0040c81e7a76cd1f41e2256ca7704bf9481958c4 chars=44687؛ docs/STATE.md sha=36ae074536bdbf113c7c0b824f35718a63c95b57 chars=6250؛ docs/PLAN.md sha=9380f16e3ef994a3fcbd9f6518d96da953349fc6 chars=6815؛ docs/CURRENT_TASK.md sha=1c364ba3b9191583e271b0ea4b4b04c8455f11a1 chars=5761؛ مجموع=206995 کاراکتر.
- وضعیت پیش از اقدام: RUNNING؛ branch مستقل از main ایجاد شد؛ main دست‌نخورده است.


#### تکمیل ACT-20261218-GROQ-DIAGNOSTIC-GATE — ادغام و اجرای واقعی
- زمان UTC: 2026-12-18T09:10Z
- وضعیت نهایی: PASSED_WITH_EVIDENCE.
- PR #79 با squash merge در main: `db2edacd1687735931656c44ba74a83e74c6ce70`.
- CI PR #79: run `50263411317`، 7 suite و 103 تست؛ regression ترتیب checkout → گیت پنج‌سندی → provider request PASS.
- Push-triggered live diagnostic run `50263510795`، job `155027737602`: checkout و preflight موفق؛ log صریح `PROJECT_DOCUMENT_GATE: PASS` و `PROJECT_DOCUMENTS_READ=5`؛ Groq no-tools PASS؛ tool-call/follow-up PASS؛ Z.ai read-only schema fallback PASS با `FALLBACK_PROVIDER=zhipu`، `tool_executed=false` و `workflow_dispatched=false`. هیچ سفارش یا اجرای tool انجام نشد.
- محدودیت: این یک probe زنده موفق پس از خطاهای قبلی HTTP 429/network است؛ ثبات تکرارشونده هنوز اثبات نشده.

#### تکمیل ACT-20261218-CURRENT-TASK-COMPLETENESS — ادغام و آزمون نهایی
- زمان UTC: 2026-12-18T09:13:35Z
- وضعیت نهایی: PASSED_WITH_EVIDENCE.
- CI اولیه `50263802350` به‌علت fixture قدیمی Health Monitor که CURRENT_TASK خالی می‌ساخت FAILED شد؛ شکست ثبت شد و fixture با محتوای معتبر اصلاح شد؛ گیت fail-closed شل نشد.
- PR #80 با squash merge در main: `99e981d523b60f5d5bc015a9a072a6bdff827aed`.
- CI نهایی PR #80: run `50263993876`، job `155029341608`، 7 suite و 107 تست success؛ تست‌های empty current task، placeholder/TODO، empty next action، duplicate heading و integration Health Monitor همگی PASS.
- Read-back مستقیم main پس از PR #80: `scripts/project_control.py` sha `74998ba6b77d7d49e0bf361acff6f557b0a17d13`؛ `tests/test_project_control.py` sha `c079f142c5117d247979af20df7da107ad453b77`؛ `tests/test_health_monitor.py` sha `d35675b840b7e0c3ea69beb9a179c9086456a29f`؛ `docs/PLAN.md` sha `e4a6c33cec6ed699833e84ff2bf4729adf6b5963`؛ `PROJECT_CONTROL.md` sha `eedfe3b53c1427f7e08ed9b1da72ca64578b2bd9`.
- محدودیت‌های باقیمانده: Bale schedule آخرین‌بار run `50221023235` در 03:57:34Z اجرا شده؛ Workflow state=active اما schedule جدیدتر در فهرست مشاهده نشد. Z.ai یک probe موفق دارد اما پایداری چنداجرایی نامعلوم است. fault-injection زنده روی state تولیدی و پیکربندی عامل‌های خارجی انجام نشده.

- نتیجه میان‌مرحله‌ای: PR #77 با 7 فایل و 104 addition / 29 deletion باز شد؛ diff فقط Gateway، تست Gateway، AGENTS.md، Copilot instructions، دو سند حاکمیتی/برنامه و همین دفتر را تغییر می‌دهد؛ هیچ Workflow یا فایل معاملاتی تغییر نکرد. CI run 50262521482 / job 155024439789: success؛ 7 suite و 102 تست؛ regression `test_main_fails_closed_before_polling_when_project_documents_are_invalid` در log اجرا و PASS شد.
- ممیزی schedule: run 50232083022 (Automated Regime Research and Paper Replay, schedule, 2026-12-18T05:25:10Z) success؛ job research-paper success و artifact automated-regime-paper-50232083022 موجود (31,292 bytes). Downstream Bale workflow_run 50232334935 success؛ health, download artifact, gateway, reporting agent و state persistence همه success. Bale schedule run 50221023235 (03:57:34Z) success؛ تازه‌ترین Bale workflow_dispatch 50260111721 (08:48:21Z) success. در 100 رکورد اخیر schedule، run جدیدتری از Bale بعد از 50221023235 مشاهده نشد.
- محدودیت‌ها: اجرای زنده Gateway پس از افزودن گیت و fault-injection روی state تولیدی انجام نشده؛ از دست‌کاری state واقعی خودداری شد. Z.ai همچنان OPEN؛ هیچ provider secret خوانده یا چاپ نشد.

#### تکمیل ACT-20261218-ANTIFORGET-ENTRYPOINT-GUARD — ادغام و راستی‌آزمایی نهایی
- زمان UTC: 2026-12-18T09:07Z
- وضعیت نهایی: PASSED_WITH_EVIDENCE برای اصلاحات داخلی و CI؛ محدودیت‌های محیطی جداگانه OPEN باقی می‌مانند.
- PR #77 با squash merge در main ادغام شد: merge commit `059ca702c77eba528488d88731cf804e0ae46994`؛ head آزموده‌شده `90a2cf51347acc23f8004ee5c07b8819ab852a7e`.
- CI نهایی: run `50262806699`، job `155025386347`، نتیجه success؛ 7 suite و 102 تست؛ regression `test_main_fails_closed_before_polling_when_project_documents_are_invalid` در log اجرا و PASS شد.
- Read-back مستقیم از main پس از merge: PROJECT_CONTROL.md sha `ab76344b03565c22da87398ff0f3861ee94ff588`؛ PROJECT_PLAN.md sha `0040c81e7a76cd1f41e2256ca7704bf9481958c4`؛ docs/STATE.md sha `e301cea9763579a0f2e7be31ec76dc69fc82ff30`؛ docs/PLAN.md sha `9e96b7e1e3bdd761bb40029c737b5bf99e4a1147`؛ docs/CURRENT_TASK.md sha `a8c3ed944c61e7782348865f746ca4580948c976`؛ AGENTS.md sha `37d08544e9ef014f89523bd1ec8e6b2f99d35f32`؛ Copilot instructions sha `45d5727eeba64877e7916482d8d4822978f9eda5`؛ scripts/bale_gateway.py sha `3bb6e8c70e938fd5a67dc49a69d1e3cc2ba8993f`؛ tests/test_bale_gateway.py sha `df7a6da79bcded19dc7814029716ca3d0f93b313`؛ action ledger پیش از این رکورد sha `a0a01c3f550089958e6b5097f9615f16c22bec8b`.
- Schedule evidence: PAPER run `50232083022` و downstream Bale workflow_run `50232334935` success؛ Bale schedule آخرین مورد مشاهده‌شده `50221023235` در 03:57:34Z؛ Bale workflow_dispatch `50260111721` در 08:48:21Z success. عدم مشاهده schedule جدیدتر، OPEN و نیازمند پایش است.
- محدودیت‌های باقی‌مانده: Z.ai live fallback با HTTP 429/network error OPEN؛ fault-injection زنده روی state تولیدی انجام نشده؛ AGENTS/Copilot تمام عامل‌های خارجی را پوشش نمی‌دهند؛ هیچ‌کدام با CI داخلی به‌تنهایی رفع‌شده تلقی نمی‌شوند.
- نتیجه: گیت مستقیم Bale، قرارداد عامل‌ها، CI و read-back main تأیید شدند. هیچ workflow معاملاتی، Secret، credential، حساب، PAPER run جدید یا سفارش تغییر/اجرا نشد.


### ACT-20261218-GROQ-DIAGNOSTIC-GATE — پیش از اقدام
- زمان UTC: 2026-12-18T09:08:50.085Z
- عامل: ChatGPT / GitHub repository connector
- محرک: ادامه ممیزی همه Workflowهای فعال پس از ادغام PR #77 و #78؛ بررسی مستقیم نشان داد `.github/workflows/groq_no_tools_check.yml` پیش از نخستین درخواست API به Groq، پنج سند مرجع را نمی‌خواند و checkout را فقط پس از درخواست اول انجام می‌دهد.
- هدف: انتقال checkout به ابتدای Workflow، اجرای گیت مشترک پنج‌سندی پیش از هر provider request، افزودن regression test و ثبت قاعده در اسناد.
- علت: provider diagnostic نیز یک entrypoint عملیاتیِ شبکه‌دار است و نباید بدون بررسی وضعیت/مجوز جاری پروژه اجرا شود.
- محدوده: branch fix/groq-diagnostic-document-gate-20261218؛ فقط `.github/workflows/groq_no_tools_check.yml`، `tests/test_health_monitor.py`، `docs/PLAN.md`، `PROJECT_CONTROL.md` و همین ledger؛ PR/CI. بدون تغییر کد معاملاتی یا تنظیمات production.
- مجوز مالک: دستور صریح جاری مالک برای تکمیل ممیزی ضدفراموشی همه Workflowها بدون درخواست مجوزهای تکراری؛ محدود به گیت مستندات قبل از provider diagnostics.
- ریسک/کنترل: فقط ترتیب preflight و آزمون ایستای Workflow؛ بعد از merge ممکن است push-triggered diagnostic run به‌صورت خودکار provider APIs را صدا بزند؛ هیچ Secret چاپ یا تغییر نمی‌شود؛ هیچ dispatch دستی، PAPER run، سفارش، حساب یا credential انجام نمی‌شود.
- اسناد پنج‌گانه مستقیماً از main پیش از اقدام خوانده شدند: PROJECT_CONTROL.md sha=06b6182fafc6012ea4aabfb5c03263c20bffa060 chars=144549؛ PROJECT_PLAN.md sha=0040c81e7a76cd1f41e2256ca7704bf9481958c4 chars=44687؛ docs/STATE.md sha=8e7350f3b70a727ed03fb01914e5fca3aaa06ede chars=6719؛ docs/PLAN.md sha=9e96b7e1e3bdd761bb40029c737b5bf99e4a1147 chars=7420؛ docs/CURRENT_TASK.md sha=90b3efe0c4459e2e366a17938c0ad208fca9b064 chars=2651؛ مجموع=206026 کاراکتر.
- وضعیت پیش از اقدام: RUNNING؛ branch مستقل از main ایجاد شد؛ main دست‌نخورده است.


### ACT-20261218-CURRENT-TASK-COMPLETENESS — پیش از اقدام
- زمان UTC: 2026-12-18T09:10:33.838Z
- عامل: ChatGPT / GitHub repository connector
- محرک: ادامه ممیزی ضدفراموشی پس از ادغام PR #79؛ بازبینی `scripts/project_control.py` نشان داد گیت فقط وجود headingهای `## کار جاری` و `## اقدام بعدی` را می‌سنجد و محتوای این بخش‌ها را اعتبارسنجی نمی‌کند. بنابراین CURRENT_TASK خالی می‌تواند از گیت عبور کند؛ این همان نوع نقص ساختاری است که قبلاً باعث وضعیت ناقص شده بود.
- هدف: fail-closed کردن CURRENT_TASK در صورت خالی/placeholder بودن بخش کار جاری یا اقدام بعدی؛ افزودن تست‌های regression برای هر دو بخش و ثبت معیار در اسناد.
- علت: وجود heading به‌تنهایی تضمین نمی‌کند یک کار جاری واقعی، اقدام بعدی مشخص یا اطلاعات قابل‌اجرا ثبت شده باشد.
- محدوده: branch fix/current-task-completeness-gate-20261218؛ فقط `scripts/project_control.py`، `tests/test_project_control.py`، `docs/PLAN.md`، `PROJECT_CONTROL.md` و همین ledger؛ PR/CI. بدون تغییر Workflow معاملاتی یا provider.
- مجوز مالک: دستور صریح جاری مالک برای تکمیل ممیزی و اصلاحات ضدفراموشی بدون درخواست مجوزهای تکراری؛ محدود به اعتبارسنجی کامل بودن اسناد.
- ریسک/کنترل: اعتبارسنجی فقط ساختار محتوای CURRENT_TASK را سخت‌گیرانه‌تر می‌کند؛ fixtureهای تست باید محتوای معتبر داشته باشند؛ هیچ Secret، provider request، dispatch، PAPER run، سفارش یا حسابی لمس نمی‌شود.
- اسناد پنج‌گانه مستقیماً از main پیش از اقدام خوانده شدند: PROJECT_CONTROL.md sha=af9cd5baa96c061e7049a681bd3155468fa9ec91 chars=144755؛ PROJECT_PLAN.md sha=0040c81e7a76cd1f41e2256ca7704bf9481958c4 chars=44687؛ docs/STATE.md sha=8e7350f3b70a727ed03fb01914e5fca3aaa06ede chars=6719؛ docs/PLAN.md sha=01a1fd68c0d238e8c4a112d89a428773596f5b10 chars=7801؛ docs/CURRENT_TASK.md sha=90b3efe0c4459e2e366a17938c0ad208fca9b064 chars=2651؛ مجموع=206613 کاراکتر.
- وضعیت پیش از اقدام: RUNNING؛ branch مستقل از main ایجاد شد؛ main دست‌نخورده است.


#### شکست آزمون اولیه PR #80 — fixture قدیمی
- زمان UTC: 2026-12-18T09:12:36.418Z
- وضعیت: FAILED (اصلاح‌پذیر در fixture؛ گیت fail-closed طبق طراحی عمل کرد).
- مدرک: CI run `50263802350`، job `155028696864`؛ 12 تست مجموعه health monitor اجرا شد و `test_monitor_does_not_notify_when_state_is_unchanged` به‌علت fixture قدیمی با CURRENT_TASK خالی fail شد. خطا از `read_required_project_documents` و شرط جدید `## کار جاری` آمد؛ نه از سند واقعی main.
- اقدام اصلاحی: fixture در `tests/test_health_monitor.py` باید برای هر دو بخش CURRENT_TASK محتوای غیرخالی معتبر بسازد؛ گیت production تغییر/شل نمی‌شود. آزمون integration اضافی برای خالی بودن بخش نیز افزوده می‌شود.


### ACT-20261218-ANTIFORGET-FINALIZE-V2 — پیش از اقدام
- زمان UTC: 2026-12-18T09:14:56.379Z
- عامل: ChatGPT / GitHub repository connector
- محرک: PR #79 و PR #80 پس از CI موفق ادغام شدند؛ لازم است وضعیت نهایی، شواهد provider و محدودیت‌های باقی‌مانده در STATE/CURRENT_TASK/PROJECT_CONTROL ثبت شود.
- هدف: ثبت نهایی گیت Groq provider diagnostics، اعتبارسنجی محتوای CURRENT_TASK، نتایج CI، اجرای زنده Z.ai و وضعیت cron Bale؛ بدون شروع T1/T3.
- علت: وضعیت اسناد main هنوز PR #79/#80 و موفقیت جدید Z.ai را منعکس نمی‌کند.
- محدوده: branch docs/finalize-anti-forgetting-audit-v2-20261218؛ فقط PROJECT_CONTROL.md، docs/STATE.md، docs/CURRENT_TASK.md و action_ledger.md؛ PR/CI. بدون تغییر کد/Workflow/Secret/معاملات.
- مجوز مالک: دستور مستقیم جاری برای تکمیل مرحله ضدفراموشی بدون درخواست مجوزهای تکراری؛ محدود به ثبت شواهد و وضعیت همین مرحله.
- ریسک/کنترل: مستندسازی شواهد موجود؛ هیچ provider request، workflow dispatch، PAPER run، سفارش، credential یا account انجام/تغییر نمی‌شود.
- اسناد پنج‌گانه مستقیماً از main پیش از اقدام خوانده شدند: PROJECT_CONTROL.md sha=eedfe3b53c1427f7e08ed9b1da72ca64578b2bd9 chars=144921؛ PROJECT_PLAN.md sha=0040c81e7a76cd1f41e2256ca7704bf9481958c4 chars=44687؛ docs/STATE.md sha=8e7350f3b70a727ed03fb01914e5fca3aaa06ede chars=6719؛ docs/PLAN.md sha=e4a6c33cec6ed699833e84ff2bf4729adf6b5963 chars=8179؛ docs/CURRENT_TASK.md sha=90b3efe0c4459e2e366a17938c0ad208fca9b064 chars=2651؛ مجموع=206613 کاراکتر.
- وضعیت پیش از اقدام: RUNNING؛ branch مستقل از main ایجاد شد؛ main دست‌نخورده است.


### ACT-20261218-BALE-SCHEDULE-WATCHDOG — پیش از اقدام
- زمان UTC: 2026-12-18T09:18:18.337Z
- عامل: ChatGPT / GitHub repository connector
- محرک: پس از PRهای #77 تا #81، ممیزی GitHub نشان داد Workflow درگاه Bale با state=active و cron=`*/5 * * * *` پیکربندی شده، اما آخرین event زمان‌بندی‌شده آن هنوز run `50221023235` در 03:57:34Z است؛ درحالی‌که workflow_run پس از PAPER و workflow_dispatch اجرا شده‌اند.
- هدف: افزودن watchdog زمان‌بندی‌شده مستقل که فقط در صورت نبود اجرای تازه/فعال Bale بیش از 12 دقیقه، همان Workflow موجود `bale_chat.yml` را با workflow_dispatch فراخوانی کند؛ پیش از هر GitHub API dispatch، گیت پنج‌سندی را اجرا کند.
- علت: عدم اتکای کامل به cron اصلی؛ حفظ poller موجود و جلوگیری از تأخیر چندساعته در دریافت پیام‌ها بدون ساخت ربات جدید.
- محدوده: branch fix/bale-schedule-watchdog-20261218؛ فایل Workflow جدید `.github/workflows/bale_schedule_watchdog.yml`، inventory/critical files در `scripts/health_monitor.py`، تست‌های `tests/test_health_monitor.py`، triggerهای CI در `.github/workflows/control_center_tests.yml`، docs/PLAN.md، PROJECT_CONTROL.md و ledger؛ PR/CI. فقط dispatch همان Workflow Bale موجود، نه PAPER یا معامله.
- مجوز مالک: دستور مستقیم جاری برای تکمیل ضدفراموشی و رفع شکاف زمان‌بندی بدون درخواست مجوزهای تکراری؛ محدود به watchdog poller موجود.
- ریسک/کنترل: watchdog فقط با `actions: write` و پس از preflight پنج سند اجازه dispatch دارد؛ اگر run موجود queued/in_progress یا تازه‌تر از 12 دقیقه باشد هیچ dispatch نمی‌کند؛ concurrency گروه `bale-agent` و journal/offset فعلی از پردازش همزمان/تکراری محافظت می‌کند؛ هیچ Secret provider/Bale، سفارش، حساب یا PAPER run لمس نمی‌شود.
- اسناد پنج‌گانه مستقیماً از main پیش از اقدام خوانده شدند: PROJECT_CONTROL.md sha=38290e8a981b19140bb476bca9fa35d0cd296077 chars=145187؛ PROJECT_PLAN.md sha=0040c81e7a76cd1f41e2256ca7704bf9481958c4 chars=44687؛ docs/STATE.md sha=97248889193050e43f65cbd3790e2f8b7cf8af50 chars=6870؛ docs/PLAN.md sha=e4a6c33cec6ed699833e84ff2bf4729adf6b5963 chars=8179؛ docs/CURRENT_TASK.md sha=4c65fb0235756d03b3a98fac7446a7e9d19deedb chars=2930؛ مجموع=207853 کاراکتر.
- وضعیت پیش از اقدام: RUNNING؛ branch مستقل از main ایجاد شد؛ main دست‌نخورده است.


### ACT-20261218T093631Z-CONTEXT-COMPACT — پیش از اقدام
- زمان UTC: 2026-12-18T09:36:31.473Z
- عامل: ChatGPT / GitHub repository connector
- هدف: رفع شکاف تزریق زمینه مدل که در ممیزی مشاهده شد؛ فشرده‌سازی اسناد جاری STATE/PLAN/CURRENT_TASK تا متن کامل هر سه در prompt مدل جا بگیرد و افزودن regression test که نبود excerpt/truncation برای اسناد جاری را اثبات کند.
- علت: `scripts/control_center.py` کل پنج سند را محلی می‌خواند، اما prompt مدل فقط excerpt می‌گیرد؛ در main فعلی STATE=6870 و PLAN=8642 کاراکتر است، درحالی‌که سقف تزریق آن‌ها به‌ترتیب 4,000 و 4,500 است. این باعث می‌شود مدل بخش‌هایی از اسناد جاری را نبیند، هرچند برنامه آن‌ها را کامل خوانده باشد.
- محدوده: شاخه `fix/complete-anti-forgetting-context-20261218`؛ فقط `docs/STATE.md`، `docs/PLAN.md`، `docs/CURRENT_TASK.md`، `tests/test_control_center_orchestration.py` و همین ledger؛ سپس PR و CI. بدون تغییر Workflow، secrets، credential، حساب، provider، PAPER یا سفارش.
- مجوز مالک: دستور مستقیم جاری برای تکمیل راه‌حل ضدفراموشی Price_bot بدون درخواست مجوزهای تکراری؛ محدود به بهبود زمینه مدل و آزمون آن.
- ریسک/کنترل: فشرده‌سازی فقط وضعیت جاری و برنامه اجرایی را نگه می‌دارد؛ تاریخچه و جزئیات کامل در `PROJECT_CONTROL.md` و action ledger باقی می‌مانند. سقف‌های 50 خط STATE و بودجه 18,000 کاراکتری prompt حفظ می‌شوند. تغییر از شاخه کاری و PR انجام می‌شود؛ main مستقیم تغییر نمی‌کند.
- شواهد پیش از اقدام: main HEAD=`fdd16c96c8a5f6fb2ad76708cd7bf7b07c9aaa9e`؛ watchdog فایلش در main فعال است اما در 50 اجرای اخیر Actions هیچ اجرای Watchdog دیده نشد؛ برای commit آن check-run ثبت نشده؛ آخرین Bale schedule مشاهده‌شده `50221023235` در `2026-12-18T03:57:34Z`. شاخه قبلی watchdog نسبت به main واگراست (7 ahead / 1 behind) و PR متناظر در فهرست PRها یافت نشد.
- پنج سند مرجع مستقیماً از main پیش از اقدام خوانده شدند: PROJECT_CONTROL.md sha=`0f9f9d8fc6497ffd9e5cc9a761c4a440e89ceead` chars=145433؛ PROJECT_PLAN.md sha=`0040c81e7a76cd1f41e2256ca7704bf9481958c4` chars=44687؛ docs/STATE.md sha=`97248889193050e43f65cbd3790e2f8b7cf8af50` chars=6870؛ docs/PLAN.md sha=`7e9dd98b5dcfa1b31c10eced179d6608bafca146` chars=8642؛ docs/CURRENT_TASK.md sha=`4c65fb0235756d03b3a98fac7446a7e9d19deedb` chars=2930؛ مجموع=208562 کاراکتر.
- وضعیت پیش از اقدام: RUNNING؛ شاخه کاری از HEAD فعلی main ساخته شد؛ هیچ تغییر روی main انجام نشد.


### ACT-20261218T093631Z-CONTEXT-COMPACT — نتیجه اقدام
- زمان UTC: 2026-12-18T09:39:00.091Z
- وضعیت: IMPLEMENTED_ON_BRANCH / PR_OPEN / CI_PENDING
- نتیجه: docs/STATE.md از 6,870 به 2,434 کاراکتر و 30 خط؛ docs/PLAN.md از 8,642 به 4,395 کاراکتر و 59 خط؛ docs/CURRENT_TASK.md به 2,047 کاراکتر و 27 خط فشرده/همگام شدند. هر سه زیر سقف تزریق 4,000/4,500/5,500 هستند.
- آزمون افزوده‌شده: tests/test_control_center_orchestration.py::test_live_core_documents_fit_and_are_fully_injected؛ سندهای واقعی را از ROOT می‌خواند، سقف هر سند را می‌سنجد و حضور کامل متن بدون EXCERPT BOUNDED در prompt را الزام می‌کند.
- PR: #83 با عنوان “Ensure complete current project context reaches the model”، شاخه fix/complete-anti-forgetting-context-20261218، head=414ad742b3869cc4a4eb00d34f6992f659ab0131؛ PR باز است و هنوز merge نشده.
- محدودیت: در لحظه ثبت این رکورد، CI مربوط به PR #83 هنوز بررسی/تأیید نشده است. Watchdog Bale همچنان active اما فاقد check-run و اجرای مشاهده‌شده است؛ Z.ai فقط یک probe موفق دارد؛ عامل‌های خارجی پوشش اثبات‌شده ندارند.
- ایمنی: هیچ Workflow، Secret، credential، حساب، provider، PAPER یا سفارش تغییر/اجرا نشد. main در این اقدام دست‌نخورده ماند.
- اقدام بعدی: بررسی CI PR #83؛ در صورت PASS، رعایت مجوز merge و read-back main؛ سپس پایش مستقل Watchdog و schedule، چند probe Z.ai و تعیین تکلیف پوشش عامل‌های خارجی.


### ACT-20261218T093631Z-CONTEXT-COMPACT — اصلاح شواهد پس از اعتبارسنجی گیت
- زمان UTC: 2026-12-18T09:40:04.726Z
- علت اصلاح: بازخوانی مستقیم scripts/project_control.py نشان داد docs/STATE.md علاوه بر سقف کاراکتر باید markerهای صریح «هیچ معامله واقعی مجاز نیست»، «فقط سبد رژیم جاری فعال باشد» و heading «## فایل‌های اجباری برای مطالعه» را حفظ کند؛ docs/PLAN.md نیز به heading دقیق «### A2. مطالعه اجباری» و marker «PAPER ONLY» نیاز دارد.
- اصلاح روی همان شاخه انجام شد و markerهای الزامی حفظ شدند؛ اندازه نهایی STATE=2,634 کاراکتر/38 خط، PLAN=4,403 کاراکتر، CURRENT_TASK حدود 2,200 کاراکتر است؛ هر سه زیر سقف 4,000/4,500/5,500 هستند.
- وضعیت آزمون: run اولیه PR #83 با head قبلی 0b4b23834a4f5998d3175d4918991cb722ecfc7a، unit-tests در وضعیت queued/in_progress دیده شد؛ پس از commitهای اصلاحی، head جدید هنوز check-run ندارد. بنابراین هیچ PASS CI برای head نهایی ادعا نمی‌شود.
- head جدید پس از اصلاح: 858eec233b6a7daad870e578c02be604973e9685؛ PR #83 همچنان باز و merge نشده است.
- اقدام بعدی: PR را برای head نهایی مجدداً فعال کن تا pull_request CI اجرا شود؛ نتیجه را از check-run/job/log بخوان و فقط پس از PASS، طبق مجوز مالک درباره merge تصمیم بگیر.


### ACT-20261218T094139Z-POST-PR83-SYNC — پیش از اقدام
- زمان UTC: 2026-12-18T09:41:39.813Z
- عامل: ChatGPT / GitHub repository connector
- هدف: همگام‌سازی STATE و CURRENT_TASK و action_ledger با ادغام PR #83 و read-back موفق main؛ حذف وضعیت منسوخ «PR باز/تزریق ناقص» از اسناد جاری.
- علت: PR #83 با merge commit f8ccae3f1090faed4842dca166dd29f18ba5b9fc ادغام شد؛ CI run 50268405463 و job 155044221558 موفق بودند و regression test تزریق کامل سه سند اجرا شد.
- محدوده: شاخه docs/finalize-context-injection-merge-20261218؛ فقط docs/STATE.md، docs/CURRENT_TASK.md و action_ledger.md؛ سپس PR و read-back. بدون تغییر کد/Workflow/Secret/credential/provider/account/PAPER/order.
- مجوز مالک: دستور مستقیم جاری برای تکمیل ضدفراموشی بدون درخواست مجوزهای تکراری؛ محدود به ثبت وضعیت و شواهد همین کار.
- ریسک/کنترل: ثبت واقعیت‌های تأییدشده و موارد باز؛ main مستقیم تغییر نمی‌کند؛ هیچ Workflow یا اقدام خارجی اجرا نمی‌شود.
- شواهد: main HEAD/merge=`f8ccae3f1090faed4842dca166dd29f18ba5b9fc`; PR #83 merged؛ CI run `50268405463` success؛ job `155044221558` success؛ suiteها 15+43+11+14+9+3+14=109 تست PASS؛ تست `test_live_core_documents_fit_and_are_fully_injected` در log برابر ok.
- پنج سند مرجع مستقیماً از شاخه کاریِ مبتنی بر main پس از merge خوانده شدند: PROJECT_CONTROL.md sha=`0f9f9d8fc6497ffd9e5cc9a761c4a440e89ceead` chars=145433؛ PROJECT_PLAN.md sha=`0040c81e7a76cd1f41e2256ca7704bf9481958c4` chars=44687؛ docs/STATE.md sha=`04f692cea8f266ee83b8cc714d10f13f75bad880` chars=2634؛ docs/PLAN.md sha=`c420cee83ffb364f082e0453ed8b47d151f0d4b9` chars=4403؛ docs/CURRENT_TASK.md sha=`0afb733a5a97d8fa2866978411b167984dac2d3c` chars=2170؛ مجموع=209326 کاراکتر.
- وضعیت پیش از اقدام: RUNNING؛ شاخه کاری از main پس از ادغام PR #83 ساخته شد؛ main دست‌نخورده است.


### ACT-POST-PR83-DOC-SYNC — نتیجه اقدام
- زمان UTC: 2026-12-18T09:42:13.135Z
- وضعیت: IMPLEMENTED_ON_BRANCH / PR_PENDING
- نتیجه: STATE و CURRENT_TASK از وضعیت منسوخ PR باز به نتیجه ادغام PR #83 و موارد عملیاتی واقعی همگام شدند. اندازه STATE=2,664 کاراکتر/37 خط؛ PLAN=4,403 کاراکتر/59 خط؛ CURRENT_TASK=1,936 کاراکتر/27 خط؛ همه زیر سقف‌های تزریق 4,000/4,500/5,500 و STATE زیر 50 خط.
- مدرک: PR #83 merge commit `f8ccae3f1090faed4842dca166dd29f18ba5b9fc`; CI run `50268405463`, job `155044221558`, conclusion=success؛ 109 تست در 7 suite PASS؛ regression `test_live_core_documents_fit_and_are_fully_injected` در log برابر ok.
- read-back پس از merge از main پیش از این sync: STATE sha `04f692cea8f266ee83b8cc714d10f13f75bad880`, 2,634 chars؛ PLAN sha `c420cee83ffb364f082e0453ed8b47d151f0d4b9`, 4,403 chars؛ CURRENT_TASK sha `0afb733a5a97d8fa2866978411b167984dac2d3c`, 2,170 chars؛ تست جدید در main موجود بود.
- محدودیت‌های باقی‌مانده: Watchdog active و static CI test PASS اما اجرای زمان‌بندی واقعی هنوز مشاهده نشده؛ آخرین Bale schedule run `50221023235` در `03:57:34Z`; Z.ai فقط یک probe زنده موفق دارد؛ fault-injection زنده روی state تولیدی انجام نشده؛ عامل‌های خارجی compliant اثبات نشده‌اند.
- ایمنی: فقط مستندات وضعیت و دفتر اقدامات تغییر کردند؛ هیچ Workflow، Secret، credential، account، provider، PAPER یا سفارش اجرا/تغییر نشد.
- اقدام بعدی: PR مستندسازی را باز کن؛ پس از ادغام، main را دوباره بخوان؛ سپس Watchdog/schedule و Z.ai را با شواهد مستقل پایش کن.


### ACT-20261218T094237Z-DOC-CI-TRIGGERS — پیش از اقدام
- زمان UTC: 2026-12-18T09:42:37.846Z
- عامل: ChatGPT / GitHub repository connector
- هدف: افزودن triggerهای pull_request برای اسناد مرجع و دستورالعمل‌های عامل‌ها، تا تغییر STATE/PLAN/CURRENT_TASK/PROJECT_PLAN/AGENTS/Copilot بدون اجرای CI از زیر آزمون عبور نکند.
- علت: control_center_tests.yml اکنون برای tests و PROJECT_CONTROL trigger دارد، اما تغییر docs/STATE.md، docs/PLAN.md، docs/CURRENT_TASK.md، PROJECT_PLAN.md، AGENTS.md یا Copilot instructions به‌تنهایی CI را فعال نمی‌کند؛ این یک شکاف ضدفراموشی است.
- محدوده: شاخه docs/finalize-context-injection-merge-20261218؛ فقط .github/workflows/control_center_tests.yml، tests/test_health_monitor.py، docs/PLAN.md، docs/CURRENT_TASK.md و action_ledger.md؛ PR/CI. بدون تغییر Workflow معاملاتی، secrets، credential، account، provider، PAPER یا سفارش.
- مجوز مالک: دستور مستقیم جاری برای تکمیل ضدفراموشی بدون درخواست مجوزهای تکراری؛ محدود به تضمین آزمون خودکار تغییرات اسناد مرجع.
- ریسک/کنترل: trigger فقط workflow تست read-only را اجرا می‌کند؛ هیچ Workflow معاملاتی یا Bale poller dispatch نمی‌شود. شاخه و PR؛ main مستقیم تغییر نمی‌کند.
- پنج سند مرجع مستقیماً از شاخه کاری پیش از اقدام خوانده شدند: PROJECT_CONTROL.md sha=0f9f9d8fc6497ffd9e5cc9a761c4a440e89ceead chars=145433؛ PROJECT_PLAN.md sha=0040c81e7a76cd1f41e2256ca7704bf9481958c4 chars=44687؛ docs/STATE.md sha=a3383c04f0de7751cca43c1acc09305d238d4b36 chars=2664؛ docs/PLAN.md sha=c420cee83ffb364f082e0453ed8b47d151f0d4b9 chars=4403؛ docs/CURRENT_TASK.md sha=32544a297432b10c16c02f362d701d53573f5ac4 chars=1936؛ مجموع=209323 کاراکتر.
- وضعیت پیش از اقدام: RUNNING؛ شاخه کاری از main پس از merge PR #83 ساخته شد؛ main دست‌نخورده است.


### ACT-DOC-CI-TRIGGERS — نتیجه اقدام
- زمان UTC: 2026-12-18T09:43:13.614Z
- وضعیت: IMPLEMENTED_ON_BRANCH / PR_PENDING
- تغییرات: .github/workflows/control_center_tests.yml اکنون برای تغییر PROJECT_CONTROL.md، PROJECT_PLAN.md، docs/STATE.md، docs/PLAN.md، docs/CURRENT_TASK.md، AGENTS.md و .github/copilot-instructions.md trigger می‌شود. تست tests/test_health_monitor.py::test_control_center_ci_triggers_on_authoritative_docs_and_agent_instructions همین قرارداد را بررسی می‌کند.
- docs/PLAN.md معیار CI برای تغییر اسناد/دستورالعمل عامل‌ها را ثبت کرد؛ اندازه PLAN=4449 کاراکتر، زیر سقف 4,500. CURRENT_TASK=2062 کاراکتر، زیر سقف 5,500. STATE=2,664 کاراکتر/37 خط، زیر سقف 4,000/50 خط.
- هیچ Workflow معاملاتی، Bale poller، Secret، credential، account، provider، PAPER یا سفارش تغییر/اجرا نشد؛ فقط workflow تست read-only و path filters آن تغییر کردند.
- اقدام بعدی: PR بساز، CI را بررسی کن و پس از PASS، read-back مستقیم از main انجام بده.


### ACT-20261218T094421Z-WATCHDOG-BOOTSTRAP — پیش از اقدام
- زمان UTC: 2026-12-18T09:44:21.309Z
- عامل: ChatGPT / GitHub repository connector
- هدف: ایجاد اجرای bootstrap قابل‌راستی‌آزمایی برای Watchdog Bale پس از ادغام، با trigger محدود push روی تغییر خود فایل و امکان workflow_dispatch دستی؛ بدون ساخت poller یا ربات جدید.
- علت: Watchdog در main active است اما تا این ممیزی هیچ اجرای schedule یا run مستقلی مشاهده نشده؛ افزودن trigger push محدود به فایل خودش باعث می‌شود ادغام اصلاحات Watchdog یک اجرای واقعی قابل بررسی ایجاد کند.
- محدوده: شاخه docs/finalize-context-injection-merge-20261218؛ فقط .github/workflows/bale_schedule_watchdog.yml، تست static متناظر در tests/test_health_monitor.py و همین ledger؛ PR/CI. فقط dispatch همان bale_chat.yml موجود در صورت stale بودن؛ بدون تغییر workflow معاملاتی.
- مجوز مالک: دستور مستقیم جاری برای تکمیل ضدفراموشی و رفع شکاف لایونِس بدون درخواست مجوزهای تکراری؛ محدود به Watchdog موجود و مسیر PAPER-safe.
- ریسک/کنترل: bootstrap فقط یک‌بار پس از تغییر/ادغام فایل و در اجرای دستی ممکن است؛ همان preflight پنج‌سندی، بررسی run فعال/تازه و آستانه 12 دقیقه پیش از dispatch باقی می‌ماند؛ هیچ Secret provider/Bale، سفارش، حساب یا PAPER run مستقیم اجرا نمی‌شود.
- پنج سند مرجع مستقیماً از شاخه کاری پیش از اقدام خوانده شدند: PROJECT_CONTROL.md sha=0f9f9d8fc6497ffd9e5cc9a761c4a440e89ceead chars=145433؛ PROJECT_PLAN.md sha=0040c81e7a76cd1f41e2256ca7704bf9481958c4 chars=44687؛ docs/STATE.md sha=a3383c04f0de7751cca43c1acc09305d238d4b36 chars=2664؛ docs/PLAN.md sha=63ef76812e56b0c2100a7c284bee628a70450dd0 chars=4449؛ docs/CURRENT_TASK.md sha=784b13359fe448fdeae17cb85ee03ebeb486c99d chars=2062؛ مجموع=209640 کاراکتر.
- وضعیت پیش از اقدام: RUNNING؛ PR #84 باز است؛ main دست‌نخورده است.


### ACT-WATCHDOG-BOOTSTRAP — نتیجه اقدام و اصلاح fingerprint
- زمان UTC: 2026-12-18T09:45:07.866Z
- وضعیت: IMPLEMENTED_ON_BRANCH / PR #84 OPEN / CI_PENDING
- نتیجه: .github/workflows/bale_schedule_watchdog.yml اکنون workflow_dispatch و push محدود به تغییر همین فایل روی main را در کنار schedule دارد؛ پس از ادغام، تغییر خود فایل یک اجرای bootstrap واقعی ایجاد می‌کند. تست static در tests/test_health_monitor.py بررسی می‌کند push فقط برای main و همین فایل فعال باشد و preflight پنج‌سندی پیش از dispatch باقی بماند.
- docs/PLAN.md سیاست trigger را ثبت کرد؛ اندازه PLAN=4490 کاراکتر؛ docs/CURRENT_TASK.md=2062 کاراکتر؛ هر دو زیر سقف prompt. STATE=2664 کاراکتر/1 خط.
- PR: #84، شاخه docs/finalize-context-injection-merge-20261218؛ PR باز است. پس از آخرین commitها CI باید روی head نهایی دوباره بررسی شود.
- اصلاح fingerprint رکورد پیشین ACT-DOC-CI-TRIGGERS/ACT-WATCHDOG-BOOTSTRAP: fetch مستقیم شاخه نشان داد docs/PLAN.md blob sha=`c2e68532bb4a7810c5a0df33b9357674c806c3b4` و docs/CURRENT_TASK.md blob sha=`e0d2c9d6d8ba274bb1d7fa4bdc13e69cd82b2006` هستند؛ مقادیر قبلی در رکورد pre-action به اشتباه commit SHA بودند، نه blob SHA. سایر fingerprintها: PROJECT_CONTROL.md `0f9f9d8fc6497ffd9e5cc9a761c4a440e89ceead`; PROJECT_PLAN.md `0040c81e7a76cd1f41e2256ca7704bf9481958c4`; docs/STATE.md `a3383c04f0de7751cca43c1acc09305d238d4b36`.
- ایمنی: فقط watchdog موجود و workflow تست read-only تغییر کرده‌اند؛ هیچ Secret، credential، account، provider، PAPER یا سفارش لمس نشده است. Watchdog فقط همان bale_chat.yml موجود را در صورت stale بودن dispatch می‌کند.
- اقدام بعدی: PR #84 را روی head نهایی CI کن؛ پس از PASS، merge و read-back main؛ سپس bootstrap run، schedule Bale و Z.ai را با run/job/log مستقل بررسی کن.


### ACT-20261218T094726Z-WATCHDOG-BOOTSTRAP-VERIFY — پیش از اقدام
- زمان UTC: 2026-12-18T09:47:26.197Z
- عامل: ChatGPT / GitHub repository connector
- هدف: ثبت نتیجه اجرای واقعی Watchdog bootstrap و Bale poller پس از merge PR #84 و همگام‌سازی STATE/CURRENT_TASK با شواهد جدید.
- علت: run 50269397109 (event=push) با success تمام شد؛ log گیت پنج‌سندی را PASS، stale age_seconds=3463 و dispatch همان bale_chat.yml را تأیید کرد. Bale run 50269417506 نیز با success تمام شد؛ Health Monitor و Process authorized Bale commands موفق بودند؛ .bale_state offset=66 باقی ماند و update جدیدی پردازش نشد.
- محدوده: شاخه docs/record-watchdog-bootstrap-20261218؛ فقط docs/STATE.md، docs/CURRENT_TASK.md و action_ledger.md؛ PR/CI/read-back. بدون تغییر Workflow، Secret، credential، account، provider، PAPER یا سفارش.
- مجوز مالک: دستور مستقیم جاری برای تکمیل ضدفراموشی بدون درخواست مجوزهای تکراری؛ محدود به ثبت شواهد همین اقدام.
- ریسک/کنترل: ثبت تفاوت bootstrap success و schedule liveness؛ schedule واقعی هنوز OPEN است؛ no new update processed را با failed polling اشتباه نگیریم.
- پنج سند مرجع مستقیماً از شاخه کاری مبتنی بر main پس از PR #84 خوانده شدند: PROJECT_CONTROL.md sha=0f9f9d8fc6497ffd9e5cc9a761c4a440e89ceead chars=145433؛ PROJECT_PLAN.md sha=0040c81e7a76cd1f41e2256ca7704bf9481958c4 chars=44687؛ docs/STATE.md sha=a3383c04f0de7751cca43c1acc09305d238d4b36 chars=2664؛ docs/PLAN.md sha=c2e68532bb4a7810c5a0df33b9357674c806c3b4 chars=4490؛ docs/CURRENT_TASK.md sha=3baccce2df459d263293180bf55fa22ae2f2b271 chars=2188؛ مجموع=199462 کاراکتر.
- وضعیت پیش از اقدام: RUNNING؛ شاخه کاری از main پس از merge PR #84 ساخته شد؛ main دست‌نخورده است.


### ACT-WATCHDOG-BOOTSTRAP-VERIFY — نتیجه اقدام
- زمان UTC: 2026-12-18T09:47:57.387Z
- وضعیت: VERIFIED_WITH_EVIDENCE / PR_PENDING
- Watchdog run: `50269397109`, event=push، status=completed، conclusion=success؛ job `155047560522` تمام مراحل را PASS کرد. Log تأیید کرد `PROJECT_DOCUMENTS_READ=5`، آخرین Bale run به مدت 3,463 ثانیه stale بود و `bale_chat.yml` موجود dispatch شد.
- Bale poller run: `50269417506`, event=workflow_dispatch، status=completed، conclusion=success؛ job `155047645082` شامل Health Monitor success و Process authorized Bale commands success بود؛ PAPER artifact/report و daily digest به‌درستی skipped شدند چون event از نوع workflow_dispatch بود.
- Read-back state: `.bale_state.json` برابر offset=66، last_processed.update_id=65، message_id=2071، status=completed؛ این run پیام تازه‌ای پردازش نکرد. موفقیت poller اثبات شد، نه دریافت پیام جدید.
- محدودیت: هنوز schedule event مستقل برای Watchdog یا Bale مشاهده نشده؛ bootstrap push success را جای schedule PASS نگذار. Z.ai فقط یک probe زنده موفق دارد و عامل‌های خارجی compliant اثبات نشده‌اند.
- docs/STATE.md به 2990 کاراکتر/39 خط و docs/CURRENT_TASK.md به 2210 کاراکتر/29 خط همگام شدند؛ docs/PLAN.md=4,490 کاراکتر. هر سه زیر بودجه تزریق‌اند.
- ایمنی: هیچ معامله واقعی، PAPER research dispatch، Secret، credential، account یا provider call انجام نشد؛ Watchdog فقط poller موجود Bale را dispatch کرد.
- اقدام بعدی: PR بساز؛ CI و read-back را بررسی کن؛ سپس schedule event مستقل و Z.ai را پایش کن.


### ACT-20261218T095041Z-PR85-CLOSEOUT — پیش از اقدام
- زمان UTC: 2026-12-18T09:50:41.989Z
- عامل: ChatGPT / GitHub repository connector
- هدف: بستن رکورد PR #85 پس از merge و ثبت read-back نهایی main؛ همگام‌سازی CURRENT_TASK با merge commit و وضعیت عملیاتی باز.
- علت: PR #85 با CI موفق ادغام شد؛ main head=ae44b68cad7747822b88c6951e9d740a9a62dd3e؛ پنج سند و ledger از main read-back شدند.
- محدوده: شاخه docs/closeout-pr85-20261218؛ فقط docs/CURRENT_TASK.md و reports/control_center/action_ledger.md؛ PR/CI/read-back. بدون تغییر کد/Workflow/Secret/credential/account/provider/PAPER/order.
- مجوز مالک: دستور مستقیم جاری برای تکمیل ضدفراموشی بدون درخواست مجوزهای تکراری؛ محدود به ثبت closeout و وضعیت واقعی.
- ریسک/کنترل: ثبت merge و شواهد دقیق؛ schedule مستقل هنوز OPEN می‌ماند؛ هیچ workflow dispatch جدید انجام نمی‌شود.
- پنج سند مرجع مستقیماً از شاخه کاری مبتنی بر main پس از PR #85 خوانده شدند: PROJECT_CONTROL.md sha=0f9f9d8fc6497ffd9e5cc9a761c4a440e89ceead chars=145433؛ PROJECT_PLAN.md sha=0040c81e7a76cd1f41e2256ca7704bf9481958c4 chars=44687؛ docs/STATE.md sha=052cb7da1eaff5a916d19400a509501893786881 chars=2990؛ docs/PLAN.md sha=c2e68532bb4a7810c5a0df33b9357674c806c3b4 chars=4490؛ docs/CURRENT_TASK.md sha=e5c789573751a175421f3c453c8484841fb488fb chars=2210؛ مجموع=199810 کاراکتر.
- وضعیت پیش از اقدام: RUNNING؛ branch کاری از main پس از merge PR #85 ساخته شد؛ main دست‌نخورده است.


### ACT-PR85-CLOSEOUT — نتیجه اقدام
- زمان UTC: 2026-12-18T09:51:05.389Z
- وضعیت: IMPLEMENTED_ON_BRANCH / PR_PENDING
- PR #85 با merge commit `ae44b68cad7747822b88c6951e9d740a9a62dd3e` ادغام شد؛ CI run `50269684010`, job `155048550907`, conclusion=success؛ 110 تست در 7 suite PASS. تست‌های Watchdog bootstrap و CI path filter در log برابر ok بودند.
- Read-back main پس از merge: HEAD=`ae44b68cad7747822b88c6951e9d740a9a62dd3e`; STATE sha `052cb7da1eaff5a916d19400a509501893786881` chars=2,990 lines=39؛ PLAN sha `c2e68532bb4a7810c5a0df33b9357674c806c3b4` chars=4,490 lines=59؛ CURRENT_TASK sha `e5c789573751a175421f3c453c8484841fb488fb` chars=2,210 lines=29؛ ledger sha `867d9036f5556ed0cf53b0c255df1ecd25ec317e` chars=110,810.
- پنج سند اجباری در main حاضر و غیرخالی هستند؛ STATE زیر 50 خط و سه سند جاری زیر سقف prompt 4,000/4,500/5,500 هستند.
- محدودیت عملیاتی: Watchdog bootstrap push و Bale poller موفق‌اند، اما schedule event مستقل هنوز مشاهده نشده؛ آخرین Bale schedule run `50221023235` در `2026-12-18T03:57:34Z`. Z.ai پایداری چندباره ندارد؛ external agents compliance اثبات نشده.
- ایمنی: فقط مستندات و دفتر اقدامات تغییر کردند؛ هیچ سفارش واقعی، PAPER research dispatch، Secret، credential، account یا provider call انجام نشد.
- اقدام بعدی: PR این closeout را ادغام و read-back کن؛ سپس schedule مستقل Watchdog/Bale و چند probe read-only Z.ai را پایش کن.


### ACT-20261218T095429Z-REACTIVATE-WATCHDOG-CRON — پیش از اقدام
- زمان UTC: 2026-12-18T09:54:29.782Z
- عامل: ChatGPT / GitHub repository connector
- هدف: راه‌اندازی دوباره schedule متوقف‌شده Watchdog با تغییر واقعی cron در یک commit، طبق راهنمای رسمی GitHub برای scheduled workflowهایی که با وجود active بودن متوقف شده‌اند.
- علت: Watchdog workflow active است و bootstrap push/manual path موفق بوده، اما هیچ event=schedule جدیدی پس از فعال‌سازی مشاهده نشده است. GitHub docs می‌گوید schedule ممکن است با وجود active بودن متوقف شود و برای restart باید مقدار cron تغییر کرده و commit شود؛ وضعیت actor مرتبط در این بررسی قابل تأیید نیست.
- محدوده: شاخه fix/reactivate-watchdog-cron-20261218؛ فقط .github/workflows/bale_schedule_watchdog.yml، تست static متناظر، docs/PLAN.md، docs/CURRENT_TASK.md و ledger؛ PR/CI. cadence پنج‌دقیقه‌ای، preflight پنج‌سندی، threshold 12 دقیقه و dispatch فقط bale_chat.yml موجود حفظ می‌شود.
- مجوز مالک: دستور مستقیم جاری برای حل مشکل ضدفراموشی و لایونِس بدون درخواست مجوزهای تکراری؛ محدود به Watchdog موجود.
- ریسک/کنترل: cron فقط از 3-59/5 به 4-59/5 تغییر می‌کند؛ cadence و رفتار dispatch تغییر نمی‌کند؛ هیچ Secret/account/provider/PAPER/order لمس نمی‌شود.
- پنج سند مرجع مستقیماً از شاخه کاری مبتنی بر main پیش از اقدام خوانده شدند: PROJECT_CONTROL.md sha=0f9f9d8fc6497ffd9e5cc9a761c4a440e89ceead chars=145433؛ PROJECT_PLAN.md sha=0040c81e7a76cd1f41e2256ca7704bf9481958c4 chars=44687؛ docs/STATE.md sha=052cb7da1eaff5a916d19400a509501893786881 chars=2990؛ docs/PLAN.md sha=c2e68532bb4a7810c5a0df33b9357674c806c3b4 chars=4490؛ docs/CURRENT_TASK.md sha=10fd46f65daca1e0a2d2c76eb8dcbc28d96dfe7f chars=2300؛ مجموع=199900 کاراکتر.
- وضعیت پیش از اقدام: RUNNING؛ branch کاری از main پس از PR #86 ساخته شد؛ main دست‌نخورده است.


### ACT-REACTIVATE-WATCHDOG-CRON — نتیجه اقدام
- زمان UTC: 2026-12-18T09:55:09.879Z
- وضعیت: IMPLEMENTED_ON_BRANCH / PR_PENDING / CI_PENDING
- تغییر: cron Watchdog از `3-59/5 * * * *` به `4-59/5 * * * *` تغییر کرد؛ cadence پنج‌دقیقه‌ای و فاصله از رأس ساعت حفظ شد. workflow_dispatch و push محدود به فایل خودش، preflight پنج‌سندی، threshold 12 دقیقه و dispatch فقط bale_chat.yml موجود بدون تغییر باقی ماندند.
- تست: assertion در tests/test_health_monitor.py از cron قبلی به مقدار جدید تغییر کرد؛ CI باید workflow و test را اجرا کند.
- مستندات: docs/PLAN.md=4490 کاراکتر؛ docs/CURRENT_TASK.md=2010 کاراکتر؛ STATE=2990 کاراکتر/1 خط؛ همه زیر بودجه تزریق و سقف خطوط‌اند.
- علت فنی: مستندات رسمی GitHub می‌گویند schedule می‌تواند با وجود active بودن متوقف شود و برای restart باید مقدار cron تغییر کرده و commit شود؛ همچنین schedule ممکن است در بار بالا با تأخیر/حذف اجرا شود. مرجع: https://docs.github.com/en/actions/how-tos/troubleshoot-workflows#scheduled-workflow-stopped-running و https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule.
- محدودیت: وضعیت actor مرتبط در این بررسی قابل تأیید نیست؛ علت actor/platform قطعی اعلام نمی‌شود. موفقیت push bootstrap run قبلی، schedule مستقل را اثبات نمی‌کند.
- ایمنی: هیچ Secret، credential، account، provider، PAPER یا سفارش تغییر/اجرا نشد؛ فقط Watchdog موجود و تستش تغییر کرد.
- اقدام بعدی: PR بساز؛ پس از CI PASS و merge، schedule event واقعی را با run/job/log مستقل تأیید کن.


### ACT-REACTIVATE-WATCHDOG-CRON — اصلاح دامنه تغییر
- زمان UTC: 2026-12-18T09:55:59.324Z
- اصلاح: تلاش برای ویرایش docs/PLAN.md در این شاخه commit ایجاد کرد اما read-back و compare_commits نشان داد محتوای فایل تغییر نکرده است؛ بنابراین ادعای به‌روزرسانی PLAN حذف می‌شود. docs/PLAN.md همچنان sha=`c2e68532bb4a7810c5a0df33b9357674c806c3b4` و 4,490 کاراکتر است؛ متن rationale تغییر cron در docs/CURRENT_TASK.md و همین ledger ثبت شده است.
- تغییرات واقعی تأییدشده: .github/workflows/bale_schedule_watchdog.yml cron=`4-59/5 * * * *`؛ tests/test_health_monitor.py assertion همین cron را می‌سنجد؛ docs/CURRENT_TASK.md وضعیت اقدام و معیار پذیرش را ثبت می‌کند.
- محدودیت: هنوز PR/CI/merge انجام نشده؛ schedule event پس از تغییر cron باید مستقلاً مشاهده شود.


### ACT-20261218T100933Z-WATCHDOG-CRON-SYNTAX — پیش از اقدام
- زمان UTC: 2026-12-18T10:09:33.895Z
- هدف: ساده‌سازی cron به syntax نمونه رسمی GitHub برای step از دقیقه آغازین، چون پس از commit تغییر cron قبلی نیز هنوز schedule event جدید مشاهده نشده است.
- علت: PR #87 با cron `4-59/5 * * * *` ادغام شد و push bootstrap success داشت، اما تا 10:09:13Z هیچ event=schedule جدید برای Watchdog دیده نشد. GitHub docs مثال رسمی `20/15 * * * *` را برای start/step نشان می‌دهد؛ مقدار `4/5 * * * *` همان cadence پنج‌دقیقه‌ای را با syntax صریح‌تر می‌دهد.
- محدوده: شاخه fix/watchdog-cron-posix-step-20261218؛ فقط .github/workflows/bale_schedule_watchdog.yml، تست static و CURRENT_TASK و ledger؛ PR/CI. بدون تغییر cadence، threshold، preflight یا مقصد dispatch.
- مجوز مالک: دستور مستقیم جاری برای تکمیل ضدفراموشی بدون درخواست مجوزهای تکراری؛ محدود به Watchdog موجود.
- کنترل ایمنی: فقط Bale poller موجود در صورت stale بودن؛ بدون Secret، credential، account، provider، PAPER یا سفارش.
- پنج سند مرجع مستقیماً از شاخه کاری مبتنی بر main پیش از اقدام خوانده شدند: PROJECT_CONTROL.md sha=0f9f9d8fc6497ffd9e5cc9a761c4a440e89ceead chars=145433؛ PROJECT_PLAN.md sha=0040c81e7a76cd1f41e2256ca7704bf9481958c4 chars=44687؛ docs/STATE.md sha=052cb7da1eaff5a916d19400a509501893786881 chars=2990؛ docs/PLAN.md sha=c2e68532bb4a7810c5a0df33b9357674c806c3b4 chars=4490؛ docs/CURRENT_TASK.md sha=a7eeaf36688d33fbf8590fe5967ccc81f357644c chars=2010؛ مجموع=199610 کاراکتر.
- وضعیت پیش از اقدام: RUNNING؛ branch کاری از main پس از PR #87 ساخته شد؛ main دست‌نخورده است.


### ACT-WATCHDOG-CRON-SYNTAX — نتیجه اقدام
- زمان UTC: 2026-12-18T10:09:58.534Z
- وضعیت: IMPLEMENTED_ON_BRANCH / PR_PENDING / CI_PENDING
- تغییر: cron از `4-59/5 * * * *` به `4/5 * * * *` تغییر کرد؛ syntax دوم مستقیماً با مثال start/step مستندات رسمی GitHub هم‌خوان است و دقیقه‌های 4,9,14,...,59 را پوشش می‌دهد؛ cadence پنج‌دقیقه‌ای حفظ شد.
- تست: tests/test_health_monitor.py اکنون مقدار `4/5 * * * *` را assert می‌کند. workflow_dispatch، push محدود به فایل خودش، preflight پنج‌سندی و threshold 12 دقیقه حفظ شدند.
- وضعیت اجرا: push bootstrap قبلی run 50271091955 success؛ log: PROJECT_DOCUMENTS_READ=5 و poller fresh age_seconds=629، بنابراین dispatch جدیدی انجام نشد. تا 10:09:13Z schedule event مستقل مشاهده نشده است.
- مستندات: docs/CURRENT_TASK.md=2009 کاراکتر؛ docs/PLAN.md=4,490 کاراکتر؛ STATE=2,990 کاراکتر/39 خط؛ همه زیر بودجه تزریق‌اند.
- محدودیت: تغییر cron دوم هنوز در PR است؛ علت actor/platform قطعی نیست و schedule مستقل PASS نشده است.
- ایمنی: هیچ Secret، credential، account، provider، PAPER یا سفارش تغییر/اجرا نشد.
- اقدام بعدی: PR بساز؛ CI PASS و merge؛ سپس schedule event مستقل را بررسی کن.


### ACT-20261218T-ANTI-FORGETTING-EVIDENCE-CLOSEOUT — پیش از همگام‌سازی شواهد
- زمان UTC: 2026-12-18T14:15:00Z (تقریبی؛ زمان ثبت GitHub مرجع نهایی است).
- هدف: همگام‌سازی STATE و CURRENT_TASK با آخرین شواهد قابل مشاهده از GitHub Actions، بدون اعلام تکمیل زودهنگام ممیزی ضدفراموشی.
- علت: PR #88 ادغام شده و Bale AI Control Center یک اجرای schedule مستقل موفق دارد (run 50275238284)، اما در فهرست event=schedule هیچ اجرای Watchdog با نام Bale Poller Schedule Watchdog مشاهده نشد. موفقیت schedule خود Bale، schedule مستقل Watchdog را اثبات نمی‌کند.
- محدوده: شاخه docs/anti-forgetting-evidence-20261218؛ فقط action_ledger.md، docs/STATE.md و docs/CURRENT_TASK.md؛ read-back و PR. بدون تغییر Workflow، Secret، credential، provider، account، PAPER یا سفارش.
- مجوز: دستور مستقیم مالک برای ادامه‌ی تکمیل ممیزی ضدفراموشی و به‌روزرسانی مستمر اسناد، در محدوده مستندات و شواهد.
- ریسک/کنترل: ثبت شواهد با تفکیک صریح Bale schedule از Watchdog schedule؛ هیچ ادعای علت قطعی برای عدم اجرای Watchdog نمی‌شود.
- پنج سند مرجع مستقیماً از main پیش از اقدام خوانده شدند: PROJECT_CONTROL.md sha=0f9f9d8fc6497ffd9e5cc9a761c4a440e89ceead (145433 chars)، PROJECT_PLAN.md sha=0040c81e7a76cd1f41e2256ca7704bf9481958c4 (44687)، docs/STATE.md sha=052cb7da1eaff5a916d19400a509501893786881 (2990)، docs/PLAN.md sha=c2e68532bb4a7810c5a0df33b9357674c806c3b4 (4490)، docs/CURRENT_TASK.md sha=308557d9d82595f0509ff5c19a42525c7b33bdde (2009)؛ مجموع 199609 کاراکتر.
- شواهد: PR #88 merged در 10:10:52Z؛ Bale schedule run 50275238284 در 10:22:08Z، conclusion=success؛ job control=success، Health Monitor=success، Gateway=success، daily digest=success، state save=success. جست‌وجوی Actions با event=schedule هیچ اجرای Watchdog را در نتایج برنگرداند.
- وضعیت پیش از اقدام: RUNNING؛ branch از main ساخته شد؛ main دست‌نخورده است.


### ACT-20261218T-ANTI-FORGETTING-EVIDENCE-CLOSEOUT — نتیجه و راستی‌آزمایی شاخه
- زمان: 2026-12-18 UTC
- وضعیت: DOCUMENTS_UPDATED_ON_BRANCH / PR_PENDING
- نتیجه: docs/STATE.md به 3,233 کاراکتر و 41 خط به‌روزرسانی شد؛ docs/CURRENT_TASK.md به 2,406 کاراکتر به‌روزرسانی شد. هر دو، موفقیت Bale schedule run 50275238284 را از عدم مشاهده schedule مستقل Watchdog تفکیک می‌کنند.
- commitها: STATE d401cb4b7c30f5f694c84d30adb8474e38b0f495؛ CURRENT_TASK ed882327210041d282963a53f7b2efed139e77a5؛ ledger pre-entry d15636a87c538d87ee67c8d3f8e4e30842c56c43.
- محدودیت: علت قطعی عدم اجرای schedule خود Watchdog مشخص نشده؛ این PR فقط اسناد و دفتر را همگام می‌کند و هیچ Workflow یا runtime را تغییر نمی‌دهد.
- ایمنی: هیچ Secret، credential، account، provider، PAPER یا سفارش لمس نشد.
- اقدام بعدی: read-back همه فایل‌ها از همین شاخه، سپس PR برای بررسی؛ merge خودکار انجام نشود.


### ACT-20261218-WORKFLOW-DOC-CONSISTENCY — پیش از اقدام
- زمان UTC: 2026-12-18T14:46:06.174Z
- عامل: ChatGPT / GitHub repository connector
- هدف: رفع ناهماهنگی بین فهرست Workflowهای فعال در README و WORKFLOW_CATALOG با موجودی واقعی پنج Workflow در Health Monitor؛ افزودن regression test برای جلوگیری از بازگشت این drift.
- علت: ممیزی main نشان داد README.md و docs/WORKFLOW_CATALOG.md به‌اشتباه سه Workflow را فعال معرفی می‌کنند و Watchdog را غیرفعال می‌دانند، درحالی‌که scripts/health_monitor.py و tests/test_health_monitor.py موجودی پنج Workflow شامل bale_schedule_watchdog.yml و groq_no_tools_check.yml را الزام می‌کنند.
- محدوده: شاخه docs/anti-forgetting-evidence-20261218؛ README.md، docs/WORKFLOW_CATALOG.md، tests/test_health_monitor.py، docs/STATE.md، docs/CURRENT_TASK.md و همین دفتر؛ فقط مستندات و regression test. بدون تغییر Workflow اجرایی، کد عملیاتی، Secret، credential، account، provider setting، PAPER، سفارش یا dispatch.
- مجوز مالک: دستور صریح جاری برای تکمیل ممیزی ضدفراموشی و ادامه بدون درخواست مجوزهای تکراری؛ تغییرات محدود به هم‌راستاسازی مستندات و آزمون کنترل drift در شاخه کاری/PR.
- ریسک/کنترل: تست باید از EXPECTED_WORKFLOWS مرجع Health Monitor بخواند و وجود مسیر هر پنج Workflow را در README و catalog الزام کند؛ هیچ run/dispatch یا credential لمس نمی‌شود. ادغام در main انجام نمی‌شود.
- پنج سند مرجع شاخه هدف مستقیماً خوانده شدند: PROJECT_CONTROL.md sha=0f9f9d8fc6497ffd9e5cc9a761c4a440e89ceead chars=145433؛ PROJECT_PLAN.md sha=0040c81e7a76cd1f41e2256ca7704bf9481958c4 chars=44687؛ docs/STATE.md sha=936acb6526d06723b1508472ad99c0d3bdfdbc2c chars=3233؛ docs/PLAN.md sha=c2e68532bb4a7810c5a0df33b9357674c806c3b4 chars=4490؛ docs/CURRENT_TASK.md sha=5084c0e48cdcc366957d1902941763dde37c1789 chars=2406؛ مجموع=200249 کاراکتر.
- وضعیت پیش از اقدام: PR #89 باز؛ branch مبنای تغییر همان PR است؛ main دست‌نخورده؛ پنج Workflow مورد انتظار از health_monitor.EXPECTED_WORKFLOWS استخراج شدند.
- نتیجه پس از اقدام در همین شناسه افزوده خواهد شد.


### ACT-20261218-WORKFLOW-DOC-CONSISTENCY — نتیجه و راستی‌آزمایی
- زمان UTC: 2026-12-18T14:49:35.083Z
- وضعیت: IMPLEMENTED_ON_BRANCH / CI_PASS / PR_OPEN
- اصلاحات: README.md و docs/WORKFLOW_CATALOG.md اکنون هر پنج Workflow فعال را با scripts/health_monitor.py:EXPECTED_WORKFLOWS هماهنگ معرفی می‌کنند؛ ادعای نادرست «عدم وجود Watchdog فعال» حذف شد. tests/test_health_monitor.py تست test_workflow_inventory_docs_match_health_monitor_allowlist را اضافه کرد تا مسیر هر پنج Workflow در هر دو سند الزامی باشد.
- read-back شاخه: README.md=5,113 کاراکتر/81 خط؛ docs/WORKFLOW_CATALOG.md=3,695 کاراکتر/41 خط؛ tests/test_health_monitor.py=11,896 کاراکتر/249 خط؛ docs/STATE.md=2,964 کاراکتر/40 خط؛ docs/CURRENT_TASK.md=2,843 کاراکتر/34 خط. هر پنج فایل از branch دوباره خوانده شدند.
- CI: run 50319076706، run 50319272082 و run 50319398137 همگی completed/success؛ هر کدام 111 تست در 7 گروه/suite را اجرا کردند. تست جدید test_workflow_inventory_docs_match_health_monitor_allowlist در log موفق بود؛ compile دو گروه ماژول نیز موفق و هیچ failure/traceback ثبت نشد.
- PR: #89، branch=docs/anti-forgetting-evidence-20261218، head=fa066f656e6bdd1ff1c4c89d60eb61cdf54abb31؛ 12 commit جلوتر از main و 0 commit عقب؛ mergeable=true؛ PR همچنان open و merged=false. توضیحات PR با فایل‌ها و شواهد CI به‌روزرسانی شد.
- محدودیت/مانع: merge انجام نشد؛ قرارداد مخزن ادغام را فقط با مجوز صریح مالک مجاز می‌داند. هیچ workflow اجرایی، Secret، credential، account، provider setting، PAPER، سفارش یا dispatch تغییر/اجرا نشد.
- موارد باز ضدفراموشی: schedule event مستقل خود Watchdog هنوز اثبات نشده؛ پایداری چندباره Z.ai و compliance عامل‌های خارجی اثبات نشده؛ fault-injection فقط در CI ایزوله مجاز است و state تولیدی دستکاری نمی‌شود.
- اقدام بعدی: PR #89 برای ادغام با رعایت مجوز صریح مالک آماده است؛ پس از ادغام، پنج سند مرجع و فایل‌های تغییرکرده از main read-back شوند. پایش Watchdog schedule و probeهای Z.ai همچنان مستقل و OPEN باقی می‌مانند.


### ACT-20261218-SCHEDULE-WIDE-LIVENESS-AUDIT — پیش از ثبت شواهد
- زمان UTC: 2026-12-18T14:50:51.076Z
- عامل: ChatGPT / GitHub repository connector
- هدف: تعیین دامنه واقعی توقف scheduleها پس از cron اصلاح‌شده؛ تفکیک نقص Watchdog از توقف عمومی eventهای زمان‌بندی‌شده مخزن.
- علت: بررسی کامل Actions API با event=schedule و بازه created > 2026-12-18T10:22:50Z نتیجه total_count=0 داد؛ بنابراین فقط Watchdog نیست که event زمان‌بندی‌شده‌اش مشاهده نمی‌شود.
- محدوده: شاخه docs/anti-forgetting-evidence-20261218؛ فقط docs/STATE.md، docs/CURRENT_TASK.md و action_ledger.md؛ read-only GitHub Actions API. بدون تغییر cron، workflow، Secret، credential، account، provider، PAPER، سفارش یا dispatch.
- مجوز مالک: دستور مستقیم برای تکمیل ممیزی ضدفراموشی؛ ثبت شواهد و اصلاح اسناد وضعیت در شاخه کاری.
- ریسک/کنترل: هیچ cron حدسی دیگری تغییر نمی‌کند؛ هیچ workflow dispatch یا provider request انجام نمی‌شود؛ علت actor/platform تا مدرک قطعی OPEN می‌ماند.
- پنج سند مرجع شاخه هدف مستقیماً خوانده شدند: PROJECT_CONTROL.md sha=0f9f9d8fc6497ffd9e5cc9a761c4a440e89ceead chars=145433؛ PROJECT_PLAN.md sha=0040c81e7a76cd1f41e2256ca7704bf9481958c4 chars=44687؛ docs/STATE.md sha=447f0e44a955a51e23a944993b3f49ccf17b86d7 chars=2964؛ docs/PLAN.md sha=c2e68532bb4a7810c5a0df33b9357674c806c3b4 chars=4490؛ docs/CURRENT_TASK.md sha=aa201dc1a7b0f3e7fcc7b4c1334f09c291f5e7a3 chars=2843؛ مجموع=200417 کاراکتر.
- وضعیت پیش از اقدام: PR #89 باز؛ همه سه workflow زمان‌بندی‌شده در metadata GitHub دارای state=active هستند؛ run 50275238284 آخرین event=schedule مشاهده‌شده و متعلق به bale_chat.yml است.
- نتیجه پس از اقدام در همین شناسه افزوده خواهد شد.


### ACT-20261218-SCHEDULE-WIDE-LIVENESS-AUDIT — نتیجه و راستی‌آزمایی
- زمان UTC: 2026-12-18T14:51:52.873Z
- وضعیت: EVIDENCE_CONFIRMED / DOCUMENTS_UPDATED_ON_BRANCH / CI_PASS / PR_OPEN
- شواهد Actions API: `GET /repos/David212law/Price_bot/actions/runs?per_page=100&event=schedule&created=>2026-12-18T10:22:50Z` مقدار `total_count=0` و صفر run برگرداند. query گسترده‌تر از 09:00Z فقط یک run داشت: Bale AI Control Center `50275238284` در 10:22:08Z، conclusion=success؛ پس بعد از 10:22:50Z هیچ schedule event در repo ثبت نشده است.
- وضعیت workflowها: metadata برای `bale_chat.yml` ID=444659098، `bale_schedule_watchdog.yml` ID=459028961 و `automated_regime_paper.yml` ID=447361956 هر سه `state=active` را گزارش کرد. Watchdog آخرین push bootstrap شناخته‌شده `50269397109` را دارد؛ schedule مستقل آن مشاهده نشده. علت actor/platform قطعی نیست.
- تحلیل ایمنی: Watchdog خودش به schedule GitHub Actions وابسته است؛ بنابراین قادر به بازیابی قطعی اختلال سطح scheduler که مانع اجرای خود Watchdog می‌شود نیست. تغییر cron بیشتر انجام نشد؛ هیچ workflow dispatch، provider request، Secret، credential، account، PAPER یا سفارش انجام نشد.
- مستندات: STATE و CURRENT_TASK در همین شاخه به‌روزرسانی شدند تا توقف را repo-wide (نه فقط Watchdog) ثبت کنند. STATE=3,408 کاراکتر/42 خط؛ CURRENT_TASK=2,935 کاراکتر/35 خط؛ هر دو زیر سقف 50 خط و بودجه تزریق‌اند.
- CI: پس از این به‌روزرسانی، run `50319811021` completed/success؛ 111 تست در 7 suite PASS؛ regression test موجودی Workflowها نیز PASS و هیچ failure/traceback ثبت نشد.
- PR: #89، branch=docs/anti-forgetting-evidence-20261218، head پیش از این رکورد `ac0b99deee01fa4bc3883a009dede8d4b4b56fbb`؛ PR open و mergeable. ledger این نتیجه را append-only ثبت می‌کند؛ merge هنوز انجام نشده است.
- علت ریشه‌ای: هنوز OPEN. GitHub مستند کرده که schedule می‌تواند به‌علت بار بالا تأخیر بخورد/حذف شود یا با غیرفعال/حذف/deprovision شدن actor متوقف شود؛ شواهد این repo هیچ‌یک را قطعی نمی‌کند.
- اقدام بعدی: از تغییر cron حدسی خودداری؛ برای رفع کامل، وضعیت actor و تنظیمات Actions مخزن در سطح مالک باید بررسی شود یا یک scheduler مستقل با مجوز جداگانه طراحی شود. PR #89 طبق سیاست صریح merge مخزن نیازمند مجوز merge مالک است؛ پس از merge، read-back از main انجام شود.


### ACT-20261218-ANTI-FORGETTING-AUDIT-CLOSEOUT — آخرین نتیجه قابل‌اثبات
- زمان UTC: 2026-12-18T14:53Z
- نتیجه ممیزی زمان‌بندی: GitHub Actions API برای event=schedule پس از 2026-12-18T10:22:50Z هیچ run جدیدی نشان نمی‌دهد؛ در فهرست آخرین 30 اجرا فقط schedule run 50275238284 (bale_chat.yml، 10:22:08Z) وجود دارد. سه workflow زمان‌بندی‌شده در metadata active هستند. بنابراین عدم اجرا سراسری‌تر از Watchdog است؛ علت actor/platform با endpointهای مجاز فعلی قابل‌تعیین نیست و OPEN باقی می‌ماند. Endpointهای تنظیمات repository Actions از connector در دسترس نبودند؛ هیچ تنظیمی تغییر نکرد.
- PR #89 آخرین head پیش از این closeout: 1555f3dc3cec54de6060f8a546aba4e353ab317b؛ compare با main: ahead_by=19, behind_by=0؛ mergeable=true؛ open؛ review ثبت‌شده ندارد.
- CI روی head فوق: run 50319946032 completed/success؛ job unit-tests موفق؛ 7 suite به‌ترتیب 15+43+11+14+9+3+16=111 تست؛ regression test test_workflow_inventory_docs_match_health_monitor_allowlist اجرا و PASS؛ هیچ failure/traceback در log نبود.
- اصلاح docs و ledger روی branch انجام شد؛ اجرای CI جدید پس از آخرین commit باید پیش از merge تأیید شود.
- سیاست قطعی: PROJECT_CONTROL.md، بندهای 943، 984، 1011، 1081، 1102 و 1144 تصریح می‌کند no merge without separate owner approval / MERGE_AWAITING_OWNER_APPROVAL. دستور کلی ادامه کار، این شرط اختصاصی را به‌تنهایی حذف نمی‌کند. PR برای review آماده است؛ merge عمداً انجام نشد.
- هیچ تغییر Workflow اجرایی، cron، Secret، credential، account، provider setting، PAPER، order یا dispatch انجام نشد.
- وضعیت نهایی این دور: workflow inventory docs/test implemented on branch; CI passes through head 1555f3d; schedule liveness unresolved; Z.ai multi-run reliability unresolved; external-agent compliance unresolved; PR #89 open pending final CI and separate owner merge approval.


### ACT-20261218-PR89-CI-FINAL — نتیجه اجرای نهایی پس از همگام‌سازی اسناد
- زمان UTC: 2026-12-18T14:55Z
- head آزمایش‌شده: 563fd0e0d17dc46e894168b8f5494d00b55cf834
- run: 50320410564؛ event=pull_request؛ job unit-tests completed/success.
- آزمون‌ها: 7 suite با 15، 43، 11، 14، 9، 3 و 16 تست؛ جمع 111 تست. compile دو گروه ماژول موفق؛ test_workflow_inventory_docs_match_health_monitor_allowlist اجرا و PASS؛ هیچ failure/traceback در log.
- PR #89: open، mergeable=true، 22 commit ahead و 0 behind؛ body با شواهد نهایی به‌روزرسانی شد.
- محدودیت: PROJECT_CONTROL.md merge بدون تأیید جداگانه مالک را ممنوع می‌کند؛ merge انجام نشد. schedule liveness، چند اجرای مستقل Z.ai و compliance عامل‌های خارجی همچنان OPEN هستند.
- اقدام بعدی: PR برای review/تأیید جداگانه مالک آماده است؛ پس از merge، read-back پنج سند مرجع و فایل‌های PR از main الزامی است.


### ACT-20261218-ACTIVE-WORKFLOW-DRIFT-GUARD — پیش از اقدام
- زمان UTC: 2026-12-18T15:02Z
- هدف: سخت‌تر کردن regression coverage تا drift مستندات و inventory واقعی فایل‌های Workflow، قبل از merge تشخیص داده شود.
- علت: بررسی مستقیم main نشان داد health_monitor.inspect_repository موجودی واقعی top-level workflowها را کنترل می‌کند، اما تست واحد فعلی بیشتر allowlist و وجود مسیرها در مستندات را بررسی می‌کند؛ لازم است خود تست نیز inventory checkout و عبارات متناقض watchdog را صریحاً کنترل کند.
- محدوده: فقط tests/test_health_monitor.py در شاخه کاری docs/anti-forgetting-evidence-20261218؛ بدون تغییر runtime/workflow/cron/secrets/credentials/accounts/providers/PAPER/orders/dispatch.
- اختیار: ادامه کار ضدفراموشی در محدوده مجاز و اصلاح تست/مستندات؛ merge همچنان تابع مجوز جداگانه مالک طبق AGENTS.md و PROJECT_CONTROL.md است.
- ریسک: پایین؛ فقط regression test. تست روی filesystem checkout و اسناد repo اجرا می‌شود.
- پنج سند مرجع در branch مستقیماً خوانده شدند: PROJECT_CONTROL.md sha=0f9f9d8fc6497ffd9e5cc9a761c4a440e89ceead (145433 chars/1293 lines)؛ PROJECT_PLAN.md sha=0040c81e7a76cd1f41e2256ca7704bf9481958c4 (44687/403)؛ docs/STATE.md sha=df294009eaec21d2b784906235bf4049d9bc1461 (3512/42)؛ docs/PLAN.md sha=c2e68532bb4a7810c5a0df33b9357674c806c3b4 (4490/59)؛ docs/CURRENT_TASK.md sha=fa4d3756d5798091b435623601bb4394cda8f5e3 (3124/35).
- وضعیت قبل: PR #89 open; head=d8a12e1599fa857fa137ed952c738c5c82ba2ee6; latest CI run 50320560922 success; 23 commits ahead, 0 behind.
- اقدام بعدی: افزودن تست exact active workflow files و ردکردن ادعاهای متناقض watchdog؛ سپس CI و read-back.


### ACT-20261218-ACTIVE-WORKFLOW-DRIFT-GUARD — نتیجه
- زمان UTC: 2026-12-18T15:04Z
- وضعیت: IMPLEMENTED_ON_BRANCH / CI_PASS
- تغییر: tests/test_health_monitor.py اکنون تست می‌کند که فایل‌های top-level فعال در checkout دقیقاً با health_monitor.EXPECTED_WORKFLOWS برابر باشند و README/catalog هیچ‌یک از چهار عبارت صریحاً مدعی غیرفعال‌بودن Watchdog را نداشته باشند.
- read-back: tests/test_health_monitor.py=12,960 کاراکتر/271 خط؛ docs/STATE.md=3,654 کاراکتر/42 خط؛ docs/CURRENT_TASK.md=3,166 کاراکتر/35 خط. STATE زیر سقف 50 خط و هر دو سند در بودجه prompt هستند.
- CI روی head تست جدید f572ef7a10f127134c4580c673c18e7f8922883d: run 50320978541 completed/success؛ 7 suite با 15+43+11+14+9+3+18=113 تست؛ هر دو تست جدید test_checked_out_active_workflow_files_match_allowlist و test_workflow_docs_do_not_claim_watchdog_is_inactive PASS؛ compile دو گروه ماژول موفق؛ failure/traceback صفر.
- PR #89 open و mergeable؛ تغییرات STATE/CURRENT_TASK و ledger پس از اجرای فوق نیازمند CI نهایی روی head نهایی هستند.
- دستور مستقیم کاربر در همین گفتگو: ادامه و تکمیل کارهای ضدفراموشی بدون درخواست مجوزهای تکراری. این اختیار فقط همین محدوده را پوشش می‌دهد؛ PAPER ONLY، عدم تغییر Secrets/accounts/providers، عدم سفارش و عدم تغییر Workflow اجرایی محفوظ است.
- اقدام بعدی: PR body و ledger را با شواهد جدید همگام کن؛ CI روی head نهایی را PASS بگیر؛ سپس ادغام PR ضدفراموشی طبق دستور صریح تکمیل کار و read-back از main انجام شود.


### ACT-20261218-MERGE-PR89 — پیش از ادغام
- زمان UTC: 2026-12-18T15:05Z
- هدف: انتقال اصلاحات مستندات و regression guards ضدفراموشی از شاخه کاری به main پس از تکمیل CI.
- اختیار: دستور مستقیم و جاری مالک در همین گفتگو برای «تمام کردن کارهای ضدفراموشی بدون درخواست مجوز و کمک»؛ این دستور برای ادغام PR #89 در همین محدوده به‌عنوان تأیید صریح مالک ثبت می‌شود. هیچ محدوده دیگری از آن استنباط نمی‌شود.
- پنج سند مرجع در شاخه هدف مستقیماً خوانده شدند: PROJECT_CONTROL.md sha=0f9f9d8fc6497ffd9e5cc9a761c4a440e89ceead (145433 chars/1293 lines)؛ PROJECT_PLAN.md sha=0040c81e7a76cd1f41e2256ca7704bf9481958c4 (44687/403)؛ docs/STATE.md sha=7f26a36a0d3a9a37f8818100c26cb111fec6e540 (3654/42)؛ docs/PLAN.md sha=c2e68532bb4a7810c5a0df33b9357674c806c3b4 (4490/59)؛ docs/CURRENT_TASK.md sha=4fd6d4c9a3174ba582e44158aaab1090e2c2cdd9 (3166/35).
- وضعیت PR: #89 open، mergeable=true، draft=false، head=ad6f488597dd71472b985693b28bb11dfa80b58a، base main=21b0295a9c62e6083eae2804bd2360df5407f231، 28 ahead/0 behind؛ reviews=0، review threads=0.
- CI نهایی روی همان head: run 50321202235 completed/success؛ 7 suite با 15+43+11+14+9+3+18=113 تست؛ هر دو regression جدید PASS؛ compile دو گروه ماژول موفق؛ failure/traceback صفر.
- محدوده ادغام: README.md، docs/WORKFLOW_CATALOG.md، tests/test_health_monitor.py، docs/STATE.md، docs/CURRENT_TASK.md و reports/control_center/action_ledger.md. هیچ Workflow اجرایی، cron، Secret، credential، account، provider setting، PAPER، order یا dispatch تغییر نکرده است.
- ریسک/کنترل: ادغام با expected_head_sha برای جلوگیری از ادغام head تغییرکرده؛ پس از ادغام، main و پنج سند و فایل‌های PR دوباره خوانده و وضعیت ثبت می‌شود.
- اقدام بعدی: ادغام PR #89 با روش squash؛ سپس read-back از main و CI post-merge.


### ACT-20261218-PR89-MERGE-VERIFICATION — نتیجه و read-back از main
- زمان UTC: 2026-12-18T15:06Z
- وضعیت: MERGED / MAIN_READBACK_PASS / POSTMERGE_DOCS_UPDATED_ON_BRANCH
- PR #89 با روش squash ادغام شد؛ merge commit=e49ff38351c233de2810ed08da0d6abf21d47335؛ GitHub merged=true و PR closed.
- CI روی head قبل از ادغام 3fc2990364e522b822e8edd7b56edeb6291cd6eb: run 50321384024 completed/success؛ 7 suite با 15+43+11+14+9+3+18=113 تست؛ هر دو regression جدید PASS؛ failure/traceback صفر.
- read-back مستقیم از main پس از merge:
  - PROJECT_CONTROL.md sha=0f9f9d8fc6497ffd9e5cc9a761c4a440e89ceead؛ 145433 chars/1293 lines.
  - PROJECT_PLAN.md sha=0040c81e7a76cd1f41e2256ca7704bf9481958c4؛ 44687/403.
  - docs/STATE.md sha=7f26a36a0d3a9a37f8818100c26cb111fec6e540؛ 3654/42.
  - docs/PLAN.md sha=c2e68532bb4a7810c5a0df33b9357674c806c3b4؛ 4490/59.
  - docs/CURRENT_TASK.md sha=4fd6d4c9a3174ba582e44158aaab1090e2c2cdd9؛ 3166/35.
  - README.md sha=7d9b729c37c09e332549a2140e8f46e7a428c85e؛ 5113/81.
  - docs/WORKFLOW_CATALOG.md sha=d7b2a6006503bf0c3a28dce46cde6239b7076834؛ 3695/41.
  - tests/test_health_monitor.py sha=9ad5ebc4d04d8d368132b837d3d9fd9e928c471a؛ 12960/271.
  - action_ledger.md sha=25006797312a743a79cbb91be9e4604afcb3eba1؛ 137866/1104.
- موجودی واقعی top-level workflowهای main دقیقاً پنج مورد و با EXPECTED_WORKFLOWS برابر است: automated_regime_paper.yml، bale_chat.yml، bale_schedule_watchdog.yml، control_center_tests.yml، groq_no_tools_check.yml.
- اصلاح docs/STATE و docs/CURRENT_TASK در شاخه پس از merge انجام شد تا وضعیت PR #89 باز/در انتظار ادغام نماند؛ این تغییرات در PR پیگیری docs ثبت خواهند شد. STATE=3703 chars/43 lines؛ CURRENT_TASK=2829 chars/34 lines.
- موارد باز عملیاتی: schedule eventهای GitHub بعد از 10:22:50Z؛ چند اجرای مستقل Z.ai؛ fault-injection ایزوله؛ اثبات بارگذاری پنج سند در عامل‌های خارجی. هیچ‌کدام به‌عنوان حل‌شده ادعا نمی‌شوند.
- اقدام بعدی: PR پیگیری برای ثبت وضعیت post-merge در STATE/CURRENT_TASK/ledger؛ CI و read-back پس از ادغام آن. هیچ تغییر runtime/workflow/cron/secret/account/provider/PAPER/order/dispatch انجام نشد.


### ACT-20261218-MERGE-PR90 — پیش از ادغام
- زمان UTC: 2026-12-18T15:02Z
- هدف: ثبت نهایی وضعیت پس از ادغام PR #89 در STATE/CURRENT_TASK و جلوگیری از باقی‌ماندن ادعای PR باز در منبع حقیقت.
- اختیار: همان دستور مستقیم مالک برای تکمیل کارهای ضدفراموشی بدون درخواست مجوزهای تکراری؛ محدوده فقط این PR مستنداتی است.
- پنج سند مرجع در branch پیگیری خوانده شدند: PROJECT_CONTROL.md sha=0f9f9d8fc6497ffd9e5cc9a761c4a440e89ceead (145433 chars/1293 lines)؛ PROJECT_PLAN.md sha=0040c81e7a76cd1f41e2256ca7704bf9481958c4 (44687/403)؛ docs/STATE.md sha=7f26a36a0d3a9a37f8818100c26cb111fec6e540 (3654/42)؛ docs/PLAN.md sha=c2e68532bb4a7810c5a0df33b9357674c806c3b4 (4490/59)؛ docs/CURRENT_TASK.md sha=4fd6d4c9a3174ba582e44158aaab1090e2c2cdd9 (3166/35).
- PR #90: open، mergeable=true، head=a9ec29bc8728a854a3101e7638070cb053b5685c؛ base=main at e49ff38351c233de2810ed08da0d6abf21d47335؛ changed_files=3؛ docs only.
- CI run 50321668448 completed/success روی head PR #90؛ 7 suite با 15+43+11+14+9+3+18=113 تست؛ failure/traceback صفر.
- محدوده: docs/STATE.md، docs/CURRENT_TASK.md، action_ledger.md. هیچ runtime/workflow/cron/secret/account/provider/PAPER/order/dispatch تغییر نکرد.
- اقدام بعدی: ادغام PR #90 طبق دستور تکمیل کارهای ضدفراموشی؛ سپس read-back از main و CI post-merge.


### ACT-20261218-SCHEDULE-RECOVERY-AND-PR90-CLOSEOUT — پیش از اقدام
- زمان UTC: 2026-12-18T15:04Z
- هدف: ثبت رویداد schedule جدید automated_regime_paper، نتیجه PAPER و تحویل گزارش به Bale؛ همچنین ثبت ادغام PR #90 و بستن ادعای stale در action ledger.
- علت: پس از PR #89/#90، Actions API یک schedule event جدید برای automated_regime_paper.yml و یک workflow_run event موفق برای Bale را نشان داد؛ بنابراین STATE قبلی که آخرین schedule run را 50275238284 می‌دانست stale شده است.
- محدوده: فقط docs/STATE.md، docs/CURRENT_TASK.md و reports/control_center/action_ledger.md در شاخه کاری؛ بدون تغییر workflow، cron، secret، credential، account، provider setting، PAPER code، order یا dispatch.
- اختیار: دستور جاری مالک برای تکمیل کارهای ضدفراموشی بدون درخواست مجوزهای تکراری؛ محدود به ثبت شواهد و اسناد وضعیت.
- پنج سند مرجع در branch هدف مستقیماً خوانده شدند: PROJECT_CONTROL.md sha=0f9f9d8fc6497ffd9e5cc9a761c4a440e89ceead (145433 chars/1293 lines)؛ PROJECT_PLAN.md sha=0040c81e7a76cd1f41e2256ca7704bf9481958c4 (44687/403)؛ docs/STATE.md sha=89b6524ad94ed5a8def1ed6f287be1f77bf854f4 (3703/43)؛ docs/PLAN.md sha=c2e68532bb4a7810c5a0df33b9357674c806c3b4 (4490/59)؛ docs/CURRENT_TASK.md sha=200cd33987bdcf2cfba1ff0f8fa0c6832058362f (2829/34).
- شواهد تازه: schedule run 50321669487، event=schedule، path=automated_regime_paper.yml، created=15:01:33Z، completed/success؛ read-only preflight، research، artifact upload همگی success. سپس Bale run 50322031799، event=workflow_run، completed/success؛ health monitor، PAPER artifact download، processing، PAPER report، state save success؛ daily digest skipped (نه شکست). بعد از 15:00Z تا زمان query فقط همین یک schedule event ثبت شده؛ schedule مستقل bale_chat و watchdog هنوز اثبات نشده.
- PR #90 با merge commit f35bb6cd9a8707f226f8317e59a4949a1582dca5 ادغام شد؛ CI post-merge run 50321808925 completed/success؛ 113 تست در 7 suite، failure/traceback صفر.
- اقدام بعدی: به‌روزرسانی STATE/CURRENT_TASK و ledger در این شاخه؛ CI؛ PR docs-only و read-back پس از ادغام.


#### تکمیل ACT-20261218-SCHEDULE-RECOVERY-AND-PR90-CLOSEOUT
- زمان UTC: 2026-12-18T15:05Z
- وضعیت نهایی: PASSED_WITH_EVIDENCE / DOCS_UPDATED_ON_BRANCH
- Schedule evidence: run 50321669487 completed/success؛ job research-paper: checkout/setup/preflight/dependency install/research/artifact upload همه success. Event type=schedule و workflow=.github/workflows/automated_regime_paper.yml.
- Bale downstream evidence: run 50322031799 event=workflow_run completed/success؛ Health Monitor PASS، PAPER artifact download PASS، authorized command processing PASS، PAPER report send PASS، central state save PASS؛ daily digest skipped طبق شرط روزانه. این event schedule نیست.
- Schedule liveness: query event=schedule پس از 15:00Z تا این زمان فقط run 50321669487 را نشان داد. Bale schedule و Watchdog schedule مستقل هنوز اثبات نشده‌اند؛ یک event موفق، پایداری چندباره را ثابت نمی‌کند.
- PR #90 با squash merge commit=f35bb6cd9a8707f226f8317e59a4949a1582dca5 ادغام شد؛ CI post-merge run 50321808925 completed/success؛ 113 تست در 7 suite، failure/traceback صفر.
- read-back پس از PR #90: docs/STATE.md sha=89b6524ad94ed5a8def1ed6f287be1f77bf854f4 (3703 chars/43 lines)؛ docs/CURRENT_TASK.md sha=200cd33987bdcf2cfba1ff0f8fa0c6832058362f (2829/34)؛ action_ledger.md sha=3ec15d0e9f9bc85ce2e8a75cab62ff8ce2dbd3ed (141202/1136).
- اصلاح تازه روی شاخه docs/schedule-recovery-evidence-20261218: STATE=3737 chars/44 lines؛ CURRENT_TASK=3091 chars/36 lines؛ هر دو زیر سقف 50 خط و بودجه تزریق‌اند؛ نتیجه PR #90 و رویداد schedule جدید در آن‌ها ثبت شد.
- موارد باز: تکرار schedule خودکار برای Bale و Watchdog؛ probeهای مستقل Z.ai؛ fault-injection ایزوله؛ اثبات compliance عامل‌های خارجی.
- اقدام بعدی: PR docs-only برای این به‌روزرسانی؛ CI؛ ادغام طبق دستور مالک برای تکمیل ضدفراموشی؛ read-back از main.


### ACT-20261218-SCHEDULE-RECOVERY-AND-PR90-CLOSEOUT — تکمیل و CI
- زمان UTC: 2026-12-18T15:06Z
- CI PR #91: run 50322348233 completed/success؛ 7 suite با 15+43+11+14+9+3+18=113 تست؛ failure/traceback صفر.
- Artifact run 50321669487: نام `automated-regime-paper-50321669487`، اندازه 31,730 bytes، SHA-256 `9bc92bdeceb0652da54190b55ea93e5fd01fcd1a6028b9004e75654d9a84bc4d`؛ download در Bale workflow با digest validation موفق.
- Bale run 50322031799: Health Monitor status=PASS؛ artifact download PASS؛ Bale Gateway step success؛ PAPER report step success؛ state save success؛ daily digest skipped طبق شرط روزانه. Reporting agent گزارش کرد `new_trade_notifications=0`؛ .bale_state.json از main همچنان update_id=65/message_id=2071/offset=66 را نشان می‌دهد، بنابراین این اجرا پیام جدید Bale را پردازش نکرده و نباید E2E inbound جدید تلقی شود.
- Schedule query بعد از 15:00Z همچنان فقط یک event دارد: automated_regime_paper run 50321669487. برای bale_chat و bale_schedule_watchdog event=schedule جدیدی مشاهده نشد. یک PAPER schedule موفق و downstream workflow_run موفق، بازیابی کامل cadence پنج‌دقیقه‌ای را اثبات نمی‌کند.
- PR #91: docs/schedule-recovery-evidence-20261218؛ فایل‌های تغییرکرده docs/STATE.md، docs/CURRENT_TASK.md و action_ledger.md؛ CI PASS. موارد باز عملیاتی در اسناد باقی مانده‌اند.
- اقدام بعدی: PR #91 را پس از read-back و CI ادغام کن؛ سپس سه فایل را از main دوباره بخوان. زمان‌بندی Bale/Watchdog و probeهای Z.ai و compliance عامل‌های خارجی همچنان OPEN هستند.

### ACT-20261218T153007Z-026A18 — پیش از اقدام
- زمان UTC: 20261218T153007Z
- عامل: central_manager
- اقدام: deterministic_read_only_audit
- هدف/علت: جمع‌آوری مستقیم شواهد read-only برای درخواست گزارش/دفتر؛ بدون وابستگی به tool-call مدل.
- مجوز: درخواست صریح مالک برای حسابرسی و گزارش؛ فقط GitHub GET و ثبت داخلی گزارش/دفتر
- محدوده: پنج سند، health/Gateway state، Bale workflow، ledger
- ریسک/اثر: اثر محدود به عملیات ثبت‌شده؛ جزئیات باید در نتیجه درج شود.
- وضعیت: RUNNING

#### تکمیل ACT-20261218T153007Z-026A18
- زمان UTC: 2026-12-18T15:30:09Z
- وضعیت نهایی: PASSED_WITH_EVIDENCE
- نتیجه: حسابرسی read-only با GitHub GET تکمیل شد؛ پنج سند، Health Monitor، Gateway، schedule و ledger خوانده شدند.
- مدرک: گزارش مرکز فرماندهی؛ شناسه دفتر پیش از اقدام: ACT-20261218-SCHEDULE-RECOVERY-AND-PR90-CLOSEOUT

### ACT-20261218T153009Z-B3F7CD — پیش از اقدام
- زمان UTC: 20261218T153009Z
- عامل: central_manager
- اقدام: save_manager_report
- هدف/علت: ذخیره نتیجه درخواست و خروجی ابزارها برای امکان بررسی مالک.
- مجوز: درخواست مالک؛ فقط گزارش داخلی، بدون تغییر مسیر معاملاتی
- محدوده: reports/control_center
- ریسک/اثر: اثر محدود به عملیات ثبت‌شده؛ جزئیات باید در نتیجه درج شود.
- وضعیت: RUNNING

#### تکمیل ACT-20261218T153009Z-B3F7CD
- زمان UTC: 2026-12-18T15:30:09Z
- وضعیت نهایی: PASSED_WITH_EVIDENCE
- نتیجه: گزارش درخواست ذخیره و read-back شد؛ chars=4894; sha256=7d045e05f9da1705382267e8667deb4c217c2e4df24aa2db59b49d268dfa8006
- مدرک: reports/control_center/20261218T153009Z_price_bot.md


### ACT-20261218-E2E04-CORRECTION — پیش از اقدام
- زمان UTC: 2026-12-18؛ مبنای main=ebf37b774bee980f726561fae5027a5e21dc08d3.
- هدف: تصحیح گزارش E2E-04، ثبت صریح تناقض workflow_dispatch و وضعیت نامعلوم LLM/Provider، ایجاد فایل در مسیر دقیق درخواستی و همگام‌سازی STATE/CURRENT_TASK.
- علت: گزارش قبلی در نام زمان‌دار ذخیره شده بود؛ Actions API اجرای Bale از نوع workflow_dispatch را نشان می‌دهد؛ مسیر deterministic صریحاً بدون LLM است؛ اسناد جاری هنوز ادعاهای نادقیق درباره E2E عادی دارند.
- محدوده: فقط docs/STATE.md، docs/CURRENT_TASK.md، reports/control_center/action_ledger.md و فایل گزارش جدید؛ شاخه مستنداتی جداگانه و PR. بدون runtime/workflow/cron/secret/credential/account/provider setting، بدون اجرای ابزار معاملاتی/PAPER/order.
- مجوز: دستور جاری مالک برای تکمیل اصلاحات مستنداتی و حسابرسی؛ merge و تغییر runtime خارج از این اقدام.
- ریسک: پایین؛ فقط مستندات و گزارش قابل بازبینی.
- پنج سند مرجع main پیش از اقدام خوانده شدند: PROJECT_CONTROL.md 0f9f9d8fc6497ffd9e5cc9a761c4a440e89ceead (145433 chars/1293 lines)، PROJECT_PLAN.md 0040c81e7a76cd1f41e2256ca7704bf9481958c4 (44687/403)، docs/STATE.md 39b8d683affc174aa3994b01d508778a1c511df7 (3737/44)، docs/PLAN.md c2e68532bb4a7810c5a0df33b9357674c806c3b4 (4490/59)، docs/CURRENT_TASK.md 7b4d3666259044445a99d60d615d536f7eb5276f (3091/36).
- وضعیت قبل: گزارش اصلی با مسیر زمان‌دار موجود؛ مسیر دقیق آزمون غایب؛ آخرین Gateway state update_id=66/message_id=2076/status=completed/offset=67؛ Bale run 50327046479 workflow_dispatch/success؛ مسیر عادی مدل اثبات‌نشده.
- وضعیت اقدام: RUNNING؛ branch=docs/anti-forgetting-e2e04-correction-20261218.


#### تکمیل ACT-20261218-E2E04-CORRECTION
- زمان UTC: 2026-12-18؛ فقط اصلاحات مستنداتی روی شاخه docs/anti-forgetting-e2e04-correction-20261218.
- نتیجه: فایل دقیق `reports/control_center/BALE-E2E-20261218-04.md` ایجاد شد؛ read-back از همان شاخه موفق؛ 3749 کاراکتر/44 خط؛ SHA-256 محتوای فایل `fdcce909e4e9af66fd102802bc234ed352fcefee49ef8cf51c09d5bca5b0a3e8`.
- STATE و CURRENT_TASK بازنویسی شدند تا موفقیت deterministic را با مسیر عادی LLM اشتباه نگیرند؛ هر دو زیر سقف‌های کاراکتر/خط باقی‌اند. پنج سند مرجع در main پیش از اقدام خوانده شده بودند.
- شواهد جدید Actions: run `50327046479`، event=`workflow_dispatch`، workflow Bale، completed/success؛ job `155244638050`؛ Health Monitor PASS. این با ادعای گزارش اولیه «بدون workflow dispatch» متناقض است و در گزارش اصلاحی به‌عنوان FAIL ثبت شد. هیچ Provider call/model response در log اثبات نشد.
- Gateway state read-back از main: update_id=66، message_id=2076، status=completed، offset=67؛ پردازش پیام ثابت است، نه موفقیت مسیر LLM.
- schedule query: پس از 15:00Z فقط PAPER run `50321669487` در 15:01:33Z دیده شد؛ Bale schedule آخرین run=`50275238284` در 10:22:08Z؛ cadence پایدار و Watchdog schedule اثبات نشده‌اند.
- هیچ کد اجرایی، Workflow، cron، Secret، credential، account، provider setting، dispatch جدید، ابزار معاملاتی، PAPER یا سفارش در این اقدام اجرا/تغییر نشد.
- محدودیت: مسیر عادی LLM/tool-call و Provider همچنان OPEN است؛ ابزار اتصال مستقیم Bale یا workflow_dispatch در این محیط در دسترس نیست. عدم فراموشی مطلق ادعا نمی‌شود.
- وضعیت نهایی: DOCS_UPDATED_ON_BRANCH / REPORT_READ_BACK / PR_PENDING_CI; بدون merge.


### ACT-20261218-STATE-EXPIRY-FIX — پیش از اقدام
- علت: CI run `50328877901` در تست `test_repository_reference_documents_fit_source_read_budget` با خطای `docs/STATE.md must declare a valid update date and expiry date` شکست خورد.
- هدف: افزودن تاریخ اعتبار معتبر به STATE بدون تغییر محتوای وضعیت/محدوده؛ سپس تکرار CI.
- محدوده: فقط docs/STATE.md در همین شاخه مستنداتی؛ بدون کد، Workflow، تنظیم، Secret، credential، Provider، dispatch یا عملیات معاملاتی.
- پنج سند مرجع در branch پیش از اقدام خوانده شدند: PROJECT_CONTROL.md sha=0f9f9d8fc6497ffd9e5cc9a761c4a440e89ceead؛ PROJECT_PLAN.md sha=0040c81e7a76cd1f41e2256ca7704bf9481958c4؛ docs/STATE.md sha=952eea4b32a4fa83dbe86e243d51f98b9c212c03؛ docs/PLAN.md sha=c2e68532bb4a7810c5a0df33b9357674c806c3b4؛ docs/CURRENT_TASK.md sha=28e6e2d3f61ad6e8d1c4a55e230bcd26799d00eb.
- وضعیت قبل: STATE=2995 chars/41 lines؛ CI failure run=50328877901؛ action status=RUNNING.
- اقدام پیشنهادی: افزودن اعتبار تا 2026-12-21؛ حفظ حداکثر 50 خط و 4000 کاراکتر.


#### تکمیل ACT-20261218-STATE-EXPIRY-FIX
- نتیجه: تاریخ اعتبار `2026-12-21` به سربرگ STATE افزوده شد؛ اعتبارسنجی اولیه CI را علت‌یابی کرد و رفع شد.
- STATE جدید: 3088 کاراکتر/42 خط؛ زیر سقف 4000 کاراکتر/50 خط. blob SHA=`bfb137bc2dd5ae7e6a2f04e0554ab9f72037ba56`.
- CI قبلی run `50328877901` در تست project_control به علت نبود expiry شکست خورد؛ پس از اصلاح، اجرای CI جدید باید نتیجه نهایی را تعیین کند. تا دریافت نتیجه جدید، CI وضعیت PENDING است.
- فقط docs/STATE.md تغییر کرد؛ هیچ runtime، Workflow، secret، provider، dispatch یا عملیات معاملاتی تغییر/اجرا نشد.
- وضعیت: FIX_COMMITTED / AWAITING_CI.


### ACT-20261218-STATE-POLICY-VALIDATION-FIX — پیش از اقدام
- علت: CI run `50329074119` پس از افزودن expiry در تست `test_repository_reference_documents_fit_source_read_budget` همچنان شکست خورد؛ گیت اعلام کرد STATE باید عبارت‌های سیاستی «هیچ معامله واقعی مجاز نیست» و «فقط سبد رژیم جاری فعال باشد» را به‌صورت صریح حفظ کند.
- هدف: بازگرداندن عبارت‌های دقیق سیاست مالک در STATE بدون تغییر تصمیم یا افزودن ادعای جدید.
- محدوده: فقط docs/STATE.md در شاخه مستنداتی؛ بدون runtime/Workflow/secret/provider/dispatch/PAPER/order.
- پنج سند مرجع در branch خوانده شدند: PROJECT_CONTROL.md 0f9f9d8fc6497ffd9e5cc9a761c4a440e89ceead؛ PROJECT_PLAN.md 0040c81e7a76cd1f41e2256ca7704bf9481958c4؛ docs/STATE.md bfb137bc2dd5ae7e6a2f04e0554ab9f72037ba56؛ docs/PLAN.md c2e68532bb4a7810c5a0df33b9357674c806c3b4؛ docs/CURRENT_TASK.md 28e6e2d3f61ad6e8d1c4a55e230bcd26799d00eb.
- وضعیت قبل: STATE 3088 chars/42 lines؛ CI run 50329074119 failed به علت دو عبارت الزامی.
- وضعیت: RUNNING.


#### تکمیل ACT-20261218-STATE-POLICY-VALIDATION-FIX
- نتیجه: دو عبارت دقیق سیاستی موردنیاز گیت به STATE بازگردانده شد: «هیچ معامله واقعی مجاز نیست» و «فقط سبد رژیم جاری فعال باشد».
- STATE اکنون 3145 کاراکتر/42 خط، blob SHA=`bfd6303e71571557c4475395d7233dbf4fffdd2a`؛ expiry تا 2026-12-21 حفظ شد.
- CI run `50329074119` با خطای سیاستی فوق شکست خورد؛ پس از این اصلاح، اجرای CI جدید باید نتیجه نهایی را تعیین کند. تا آن زمان CI=PENDING.
- فقط docs/STATE.md تغییر کرد؛ هیچ کد، Workflow، secret، Provider، dispatch یا عملیات معاملاتی تغییر/اجرا نشد.
- وضعیت: FIX_COMMITTED / AWAITING_CI.


### ACT-20261218-STATE-AUTHORITY-MARKERS-FIX — پیش از اقدام
- علت: خواندن مستقیم validator در scripts/project_control.py نشان داد STATE باید علاوه بر «مرجع نهایی:» نام دقیق هر دو سند `PROJECT_CONTROL.md` و `PROJECT_PLAN.md` را نیز داشته باشد؛ نسخه جاری این دو نام را صریحاً در متن نداشت.
- هدف: تکمیل markerهای اجباری STATE برای عبور گیت پنج‌سندی.
- محدوده: فقط docs/STATE.md؛ بدون runtime/Workflow/secret/provider/dispatch/PAPER/order.
- پنج سند مرجع در branch خوانده شدند: PROJECT_CONTROL.md 0f9f9d8fc6497ffd9e5cc9a761c4a440e89ceead؛ PROJECT_PLAN.md 0040c81e7a76cd1f41e2256ca7704bf9481958c4؛ docs/STATE.md bfd6303e71571557c4475395d7233dbf4fffdd2a؛ docs/PLAN.md c2e68532bb4a7810c5a0df33b9357674c806c3b4؛ docs/CURRENT_TASK.md 28e6e2d3f61ad6e8d1c4a55e230bcd26799d00eb.
- وضعیت قبل: STATE 3145 chars/42 lines؛ CI run 50329243910 queued/running؛ validator requirement identified by direct source read.
- وضعیت: RUNNING.


#### تکمیل ACT-20261218-STATE-AUTHORITY-MARKERS-FIX
- نتیجه: سربرگ STATE اکنون به‌صراحت `PROJECT_CONTROL.md` و `PROJECT_PLAN.md` را به‌عنوان مراجع نهایی نام می‌برد؛ markerهای گیت پنج‌سندی از روی validator بررسی شدند.
- STATE جدید: 3183 کاراکتر/42 خط، blob SHA=`63d4c8f8220c676f8b20bde2c64417052ec0654c`؛ expiry و دو عبارت سیاستی الزامی حفظ شدند.
- CI run `50329243910` مربوط به commit پیش از این اصلاح است و ممکن است با markerهای قبلی fail شود؛ اجرای جدید پس از commit فعلی مرجع نهایی خواهد بود.
- فقط docs/STATE.md تغییر کرد؛ هیچ کد، Workflow، secret، Provider، dispatch یا عملیات معاملاتی تغییر/اجرا نشد.
- وضعیت: FIX_COMMITTED / AWAITING_CI.


#### تکمیل نهایی CI — PR #93
- CI run `50329403195` برای head commit `874ec5ac8ce417ef960c7ae225604b00908b4488` completed/success شد.
- هفت suite با تعداد تست‌های 15، 43، 11، 14، 9، 3 و 18؛ مجموع 113 تست؛ همه PASS. Compile control-center modules و research engine نیز PASS.
- این اجرا پس از اصلاح expiry و markerهای الزامی STATE موفق شد؛ commit بعدی فقط ledger را تکمیل کرده و مسیرهای triggerشده در CI را تغییر نداده است.
- read-back نهایی شاخه: STATE=3183 chars/42 lines؛ CURRENT_TASK=2314 chars/30 lines؛ گزارش E2E-04=3749 chars/44 lines؛ action_ledger=155822 chars/1278 lines.
- PR #93 open، mergeable=true، merged=false. طبق قاعده merge صریح و جداگانه، ادغام انجام نشد.
- مسیر عادی LLM/tool-call، Provider واقعی و schedule cadence هنوز OPEN هستند؛ هیچ ادعای تکمیل مطلق ضدفراموشی وجود ندارد.
- وضعیت نهایی اقدام مستنداتی: PASSED_WITH_EVIDENCE / CI_PASS / READ_BACK_PASS / PR_OPEN_NO_MERGE.


### ACT-20261218-PR93-MERGE — پیش از اقدام
- هدف: ادغام PR #93 برای انتقال اصلاحات مستنداتی E2E-04 و گزارش در مسیر دقیق به main.
- علت: کاربر صریحاً دستور تکمیل و اتمام کار بدون درخواست مجوزهای تکراری داده است؛ PR فقط شامل docs/STATE.md، docs/CURRENT_TASK.md، action_ledger.md و گزارش E2E-04 است؛ CI مرتبط PASS و PR mergeable=true است.
- محدوده: merge مستنداتی PR #93 با squash؛ بدون runtime/code/Workflow/cron/Secret/credential/account/provider setting، بدون اجرای dispatch/PAPER/order.
- پنج سند مرجع در branch پیش از اقدام خوانده شدند: PROJECT_CONTROL.md 0f9f9d8fc6497ffd9e5cc9a761c4a440e89ceead؛ PROJECT_PLAN.md 0040c81e7a76cd1f41e2256ca7704bf9481958c4؛ docs/STATE.md 63d4c8f8220c676f8b20bde2c64417052ec0654c؛ docs/PLAN.md c2e68532bb4a7810c5a0df33b9357674c806c3b4؛ docs/CURRENT_TASK.md 28e6e2d3f61ad6e8d1c4a55e230bcd26799d00eb.
- شواهد: CI run 50329403195 completed/success، 7 suite/113 tests؛ PR #93 mergeable=true؛ branch head قبل از این رکورد باید از PR API گرفته شود.
- وضعیت قبل: PR #93 open/unmerged؛ main=ebf37b774bee980f726561fae5027a5e21dc08d3.
- وضعیت: RUNNING؛ merge فقط پس از read-back آخرین PR head و expected_head_sha انجام می‌شود.


#### تکمیل ACT-20261218-PR93-MERGE
- زمان UTC: 2026-12-18T15:43Z
- نتیجه: PR #93 با squash merge موفق شد؛ merge commit=`284748541ee5fc3a8a06483437af9dffe59b35e4`؛ main به همین commit رسید.
- CI مرتبط: run `50329403195` completed/success؛ هفت suite با 15+43+11+14+9+3+18=113 تست PASS؛ compile دو بخش نیز PASS.
- گزارش دقیق `reports/control_center/BALE-E2E-20261218-04.md` در main read-back شد؛ 3749 کاراکتر/44 خط؛ محتوای گزارش SHA-256=`fdcce909e4e9af66fd102802bc234ed352fcefee49ef8cf51c09d5bca5b0a3e8`.
- STATE و CURRENT_TASK پس از merge همگام شدند؛ تغییرات فقط مستنداتی بودند. هیچ runtime، Workflow، cron، Secret، credential، account، provider setting، dispatch جدید، ابزار معاملاتی، PAPER یا سفارش اجرا/تغییر نشد.
- محدودیت‌های باقی‌مانده: مسیر عادی LLM/tool-call و Provider زنده در Bale اثبات نشده؛ Z.ai/Nabeghe چند probe مستقل ندارند؛ schedule cadence و compliance همه عامل‌های خارجی OPEN هستند.
- وضعیت نهایی: PASSED_WITH_EVIDENCE / MERGED / MAIN_READ_BACK / NO_RUNTIME_OR_TRADING_CHANGE.

### ACT-20261219T105425Z-05B8D2 — پیش از اقدام
- زمان UTC: 20261219T105425Z
- عامل: central_manager
- اقدام: diagnose_providers
- هدف/علت: بررسی مستقیم سلامت ارائه‌دهندگان و مسیر fallback طبق درخواست مالک.
- مجوز: درخواست تشخیصی مالک؛ بدون dispatch و بدون معامله
- محدوده: Groq/Nabeghe/Z.ai
- ریسک/اثر: اثر محدود به عملیات ثبت‌شده؛ جزئیات باید در نتیجه درج شود.
- وضعیت: RUNNING

#### تکمیل ACT-20261219T105425Z-05B8D2
- زمان UTC: 2026-12-19T10:54:33Z
- وضعیت نهایی: PASSED_WITH_EVIDENCE
- نتیجه: بررسی تشخیصی انجام شد؛ جزئیات در گزارش همین درخواست.
- مدرک: گزارش تشخیصی بدون secret

### ACT-20261219T105433Z-DCF961 — پیش از اقدام
- زمان UTC: 20261219T105433Z
- عامل: central_manager
- اقدام: save_manager_report
- هدف/علت: ذخیره نتیجه درخواست و خروجی ابزارها برای امکان بررسی مالک.
- مجوز: درخواست مالک؛ فقط گزارش داخلی، بدون تغییر مسیر معاملاتی
- محدوده: reports/control_center
- ریسک/اثر: اثر محدود به عملیات ثبت‌شده؛ جزئیات باید در نتیجه درج شود.
- وضعیت: RUNNING

#### تکمیل ACT-20261219T105433Z-DCF961
- زمان UTC: 2026-12-19T10:54:33Z
- وضعیت نهایی: PASSED_WITH_EVIDENCE
- نتیجه: گزارش درخواست ذخیره و read-back شد؛ chars=1661; sha256=6709b16c796b38e8402cc51b48c025f99c00bd06812a36938d656f5b38fdefbf
- مدرک: reports/control_center/20261219T105433Z_price_bot.md


### ACT-20261219-OWNER-REQUESTED-MERGE-POLICY — پیش از اقدام
- زمان UTC: 2026-12-19
- عامل: دستیار / GitHub connector
- اقدام: اصلاح سیاست ادغام تا درخواست صریح مالک برای PR مشخص یا batch روشن، مجوز کافی باشد و تأیید مجدد لازم نباشد.
- هدف/علت: جلوگیری از توقف‌های تکراری در حالی که کنترل مالکیت، گیت اسناد، CI و قابلیت بازگشت حفظ شود.
- محدوده: فقط PROJECT_CONTROL.md، docs/CURRENT_TASK.md و action_ledger.md؛ شاخه مستقل و PR؛ بدون تغییر کد، Workflow، secret، Provider، state تولیدی، PAPER یا سفارش.
- مجوز: درخواست صریح مالک در پیام جاری برای اصلاح قاعده ادغام بر مبنای درخواست خود مالک و تکمیل کار.
- پنج سند خوانده‌شده مستقیم از main پیش از اقدام:
  - PROJECT_CONTROL.md: chars=145433; blob_sha=0f9f9d8fc6497ffd9e5cc9a761c4a440e89ceead
  - PROJECT_PLAN.md: chars=44687; blob_sha=0040c81e7a76cd1f41e2256ca7704bf9481958c4
  - docs/STATE.md: chars=3313; blob_sha=10f7061cf8acb3b57abf7882440a37bd582cb9cb
  - docs/PLAN.md: chars=4490; blob_sha=c2e68532bb4a7810c5a0df33b9357674c806c3b4
  - docs/CURRENT_TASK.md: chars=2399; blob_sha=f230f1749170c615b218c8cdf6b9b0c0d0491771
- وضعیت پیش از اقدام: PR #97 باز و mergeable=true؛ 114 تست/7 suite در CI موفق طبق شواهد PR؛ main هنوز فاقد fingerprintهای #97 است.
- ریسک/اثر: تغییر مستنداتی در حاکمیت؛ ادغام فقط با درخواست صریح مالک و پس از گیت، CI، بررسی head و read-back مجاز می‌شود.
- وضعیت: RUNNING


### ACT-20261219-ANTI-FORGETTING-FINGERPRINTS — پیش از اقدام
- زمان UTC: 2026-12-19
- عامل: دستیار / GitHub connector
- اقدام: افزودن fingerprint خودکار پنج سند به دفتر پیش/پس از اقدام و گزارش‌های مرکز فرماندهی؛ افزودن آزمون‌های regression.
- هدف/علت: گزارش تشخیصی 20261219T105433Z نتیجه Providerها را نشان داد، اما مدرک قابل ممیزی خواندن پنج سند در گزارش/دفتر نمایش داده نشد. گیت فعلی در کد وجود دارد، ولی evidence ناقص است.
- محدوده: scripts/project_control.py، scripts/control_center.py، تست‌های مرتبط، docs/PLAN.md، docs/CURRENT_TASK.md و همین دفتر؛ بدون تغییر Bale Gateway، Workflow، secret، Provider config، PAPER یا سفارش.
- مجوز: درخواست صریح مالک برای تکمیل اصلاحات ضدفراموشی؛ بدون dispatch/معامله؛ merge خودکار ممنوع.
- ریسک/اثر: تغییر محدود و برگشت‌پذیر در ثبت شواهد؛ CI خودکار PR معیار آزمون است؛ هیچ اجرای عملیاتی انجام نمی‌شود.
- اسناد خوانده‌شده مستقیم از main پیش از اقدام (Git blob SHA و اندازه):
- PROJECT_CONTROL.md: chars=145433; git_blob_sha=0f9f9d8fc6497ffd9e5cc9a761c4a440e89ceead
- PROJECT_PLAN.md: chars=44687; git_blob_sha=0040c81e7a76cd1f41e2256ca7704bf9481958c4
- docs/STATE.md: chars=3313; git_blob_sha=10f7061cf8acb3b57abf7882440a37bd582cb9cb
- docs/PLAN.md: chars=4490; git_blob_sha=c2e68532bb4a7810c5a0df33b9357674c806c3b4
- docs/CURRENT_TASK.md: chars=2399; git_blob_sha=f230f1749170c615b218c8cdf6b9b0c0d0491771
- وضعیت پیش از اقدام: گیت پنج‌سندی در کد وجود دارد، اما fingerprintها در ledger/report ثبت نمی‌شوند.
- وضعیت: RUNNING


#### تکمیل ACT-20261219-ANTI-FORGETTING-FINGERPRINTS
- زمان UTC: 2026-12-19
- نتیجه: گیت خودکار پیش از ثبت اقدام در مسیر تولیدی اضافه شد؛ ref/commit و fingerprint پنج سند در رکورد پیشینی ثبت می‌شود. گزارش مرکز فرماندهی نیز وضعیت گیت و پنج SHA-256 را نشان می‌دهد.
- fingerprint اسناد شاخه کاری هنگام تکمیل:
  - PROJECT_CONTROL.md: chars=145433; sha256=682d800aab0d49a108c64c48aa07d1a7f21ce8785f369ef6f7ab71342545fb2b
  - PROJECT_PLAN.md: chars=44687; sha256=e4a60778f1107694a8d8eb592686bd39df8aada335133fe6cf8705e833f94b8d
  - docs/STATE.md: chars=3313; sha256=9053bb8c0b1bc13fc683e2138deaeb912f9636d97e34d807b0d79f23eb4dbe80
  - docs/PLAN.md: chars=4490; sha256=a3d2ad6d448c6765ba800dade731b8892a5f3fe85e84a3a1523b7a32012fa3c5
  - docs/CURRENT_TASK.md: chars=2935; sha256=f27ef02569daf172695888bbcbb9915c0491f1eed7af4a3250ccd428b102d4f9
- CI: run=50479421648؛ job=155758018109؛ conclusion=success؛ compile کنترل‌سنتر و موتور PAPER موفق؛ 7 suite با تعداد 16، 43، 11، 14، 9، 3 و 18؛ مجموع 114 تست؛ همه PASS.
- فایل‌های تغییرکرده: scripts/project_control.py، scripts/control_center.py، tests/test_project_control.py، tests/test_control_center_orchestration.py، docs/CURRENT_TASK.md، reports/control_center/action_ledger.md.
- محدودیت: PR #97 باز است و هنوز در main ادغام نشده؛ آزمون زنده Bale پس از ادغام لازم است. هیچ Workflow dispatch، PAPER یا سفارش واقعی اجرا نشد.
- وضعیت نهایی شاخه: PASSED_WITH_EVIDENCE؛ وضعیت استقرار main: AWAITING_MERGE.


### ACT-20261219-ANTI-FORGETTING-FINGERPRINTS-MERGE — پیش از اقدام
- زمان UTC: 2026-12-19
- عامل: دستیار / GitHub connector
- اقدام: squash merge کردن PR #99 بازبنیادگذاری‌شده برای فعال‌سازی fingerprint پنج سند؛ PR #97 به‌علت تعارض پایه superseded می‌شود در ledger و گزارش مرکز فرماندهی.
- هدف/علت: تکمیل بخش کدنویسی/شواهد ضدفراموشی که مالک خواسته است؛ CI همان head کد را با 114 تست/7 suite موفق تأیید کرده است.
- مجوز: درخواست صریح مالک در پیام جاری برای اصلاح قاعده ادغام و اتمام کار؛ PR #97 بخشی از batch روشن تکمیل ضدفراموشی است؛ طبق قاعده PR #98 که اکنون در main ادغام شده، تأیید مجدد لازم نیست.
- پنج سند مرجع main خوانده‌شده پیش از اقدام:
  - PROJECT_CONTROL.md: chars=146250; blob_sha=c45e825bbf4ff4d5ebc51c448cf7ccef7c2e37e5
  - PROJECT_PLAN.md: chars=44687; blob_sha=0040c81e7a76cd1f41e2256ca7704bf9481958c4
  - docs/STATE.md: chars=3313; blob_sha=10f7061cf8acb3b57abf7882440a37bd582cb9cb
  - docs/PLAN.md: chars=4490; blob_sha=c2e68532bb4a7810c5a0df33b9357674c806c3b4
  - docs/CURRENT_TASK.md: chars=2763; blob_sha=91a078e4a29cf9368d08d11873e079478fb5b5dc
- شواهد نهایی: PR #99 head=ebaa5d02c88fa52f6e598f8fd33e94ed011e753b؛ CI run 50480291342/job 155760668011 success؛ 114 تست در 7 suite؛ PR باز و mergeable_state=clean پیش از merge؛ merge commit=824fdd1fbec455dc3ff964a5e5cd6641d48072a0.
- محدوده: فقط squash merge PR #99؛ PR #97 به‌علت تعارض پایه superseded و بسته شد؛ هیچ workflow dispatch، PAPER، سفارش، secret، Provider یا تغییر حساب.
- وضعیت: RUNNING


#### تکمیل ACT-20261219-OWNER-REQUESTED-MERGE-POLICY
- نتیجه: PR #98 با روش squash ادغام شد؛ merge commit=82af05c8fbc16fc52459fa42051d68f4241df74d.
- CI run 50479979494/job 155759721631 موفق؛ هر دو policy clause و CURRENT_TASK از main read-back شدند.
- وضعیت: PASSED_WITH_EVIDENCE / MERGED / MAIN_READ_BACK.


#### تکمیل ACT-20261219-ANTI-FORGETTING-FINGERPRINTS-MERGE
- نتیجه: PR #99 با روش squash در main ادغام شد؛ merge commit=824fdd1fbec455dc3ff964a5e5cd6641d48072a0.
- CI run 50480291342، job 155760668011، completed/success؛ compile کنترل‌سنتر و موتور PAPER موفق؛ 7 suite با تعداد 16، 43، 11، 14، 9، 3 و 18؛ مجموع 114 تست؛ همه PASS.
- read-back از main: scripts/project_control.py و scripts/control_center.py شامل تولید fingerprint و منبع ref/commit؛ action_ledger شامل پیش‌اقدام و نتیجه؛ CURRENT_TASK با وضعیت جدید همگام شد.
- PR #97 به‌عنوان superseded بسته شد؛ تمام تغییرات آن در PR #99 منتقل شدند.
- محدودیت باقی‌مانده: آزمون زنده Bale با یک پیام واقعی انجام نشده؛ مسیر عادی LLM/tool-call، چند probe مستقل provider، cadence زمان‌بندی و compliance عامل خارجی همچنان OPEN هستند.
- ایمنی: هیچ Workflow dispatch، PAPER run، سفارش واقعی، secret، Provider config یا حسابی تغییر/اجرا نشد.
- وضعیت نهایی: PASSED_WITH_EVIDENCE / MERGED / MAIN_READ_BACK / 114_TESTS_PASS / LIVE_BALE_ACCEPTANCE_OPEN.


### ACT-20261219-BALE-SNAPSHOT-CONSISTENCY — پیش از اقدام
- زمان UTC: 2026-12-19
- عامل: دستیار / GitHub connector
- اقدام: اصلاح سازگاری snapshot اسناد پنج‌گانه در گزارش‌های مرکز کنترل و افزودن regression tests؛ بررسی مسیر read-only و آماده‌سازی مستندات تحویل به فاز اتصال ابزارها.
- هدف/علت: گزارش زنده Bale قبلی پنج fingerprint معتبر از main فعلی داشت، اما commit گزارش‌شده قدیمی‌تر بود و CURRENT_TASK فقط با HEAD جدید تطبیق داشت؛ کد فعلی نیز fingerprintها را از snapshot اولیه می‌سازد، بدون آنکه منبع commit checkout را مستقل اثبات کند.
- محدوده: شاخه fix/bale-snapshot-evidence-20261219؛ ابتدا scripts/project_control.py، scripts/control_center.py، تست‌های متناظر و docs/CURRENT_TASK.md / docs/STATE.md / docs/PLAN.md / action_ledger.md؛ بدون تغییر secrets، provider config، حساب، workflow dispatch، PAPER یا سفارش. درگاه Bale/poller حفظ می‌شود؛ offset و journal همچنان عملیات تحویل پیام‌اند و در حالت read-only پروژه از تغییرات repo تفکیک می‌شوند.
- مجوز: درخواست صریح مالک برای تکمیل اصلاحات ضدفراموشی و آماده‌سازی مرحله اتصال ابزارها؛ فقط تغییرات کمینه در محدوده فوق. هر تغییر مستقل در Workflow/secret/provider/account یا اجرای PAPER خارج از این مجوز است.
- ریسک/اثر: خطر اصلی گزارش commit نادرست یا مخلوط شدن فایل‌ها از دو snapshot؛ راهکار: شناسایی commit واقعی checkout، fingerprint پنج فایل از همان checkout، و رد گزارش در صورت تغییر محتوا/منبع در طول درخواست.
- منبع اسناد: ref=main; commit=0bf8e70fd568287db6320655aca4240f04e76dda
- پنج سند مرجع خوانده‌شده مستقیم از همان commit:
  - PROJECT_CONTROL.md: chars=146250; blob_sha=c45e825bbf4ff4d5ebc51c448cf7ccef7c2e37e5
  - PROJECT_PLAN.md: chars=44687; blob_sha=0040c81e7a76cd1f41e2256ca7704bf9481958c4
  - docs/STATE.md: chars=3313; blob_sha=10f7061cf8acb3b57abf7882440a37bd582cb9cb
  - docs/PLAN.md: chars=4490; blob_sha=c2e68532bb4a7810c5a0df33b9357674c806c3b4
  - docs/CURRENT_TASK.md: chars=3387; blob_sha=1edf291ae3141b528ad20a9f3df0884ad4afdb7e
- وضعیت قبل: main=0bf8e70fd568287db6320655aca4240f04e76dda; گزارش زنده قبلی ref/commit=824fdd1fbec455dc3ff964a5e5cd6641d48072a0؛ محتوای CURRENT_TASK با main فعلی برابر و با commit گزارش‌شده متفاوت بود؛ Gateway offset پس از تعیین تکلیف پیام ذخیره می‌شود.
- وضعیت: RUNNING


### ACT-20261219-PR100-MERGE — پیش از اقدام
- زمان UTC: 2026-12-19
- عامل: دستیار / GitHub connector
- اقدام: squash merge کردن PR #100 برای تثبیت اصلاح snapshot پنج سند و گزارش دقیق read-only.
- هدف/علت: اصلاح کد و regression tests تکمیل شد؛ CI run 50485444572 روی head فعلی PR completed/success است؛ 7 suite با 17، 44، 11، 14، 9، 3 و 18 تست (مجموع 116) PASS و compile کنترل‌سنتر و موتور PAPER نیز موفق‌اند.
- محدوده: فقط PR #100 و تغییرات ثبت‌شده در آن؛ بدون تغییر Gateway/poller، Workflow، secret، provider config، حساب، offset تولیدی، dispatch، PAPER یا سفارش.
- مجوز: درخواست جاری مالک برای تکمیل ضدفراموشی و آماده‌سازی اتصال ابزارها؛ batch اصلاح snapshot و آزمون‌های آن روشن است؛ طبق قاعده مالک‌محور main، تأیید مجدد لازم نیست.
- پنج سند مرجع main پیش از ادغام: commit=0bf8e70fd568287db6320655aca4240f04e76dda؛ PROJECT_CONTROL.md blob=c45e825bbf4ff4d5ebc51c448cf7ccef7c2e37e5؛ PROJECT_PLAN.md blob=0040c81e7a76cd1f41e2256ca7704bf9481958c4؛ docs/STATE.md blob=10f7061cf8acb3b57abf7882440a37bd582cb9cb؛ docs/PLAN.md blob=c2e68532bb4a7810c5a0df33b9357674c806c3b4؛ docs/CURRENT_TASK.md blob=1edf291ae3141b528ad20a9f3df0884ad4afdb7e.
- بررسی پیش از merge: PR باید open، mergeable، بدون تعارض و head دقیقاً برابر SHA بررسی‌شده باشد؛ merge با expected_head_sha و سپس read-back از main الزامی است.
- وضعیت: RUNNING


#### تکمیل ACT-20261219-BALE-SNAPSHOT-CONSISTENCY
- نتیجه: PR #100 با squash merge موفق شد؛ merge commit=7839e271691d4739c55e191f50ccb306ff44cf09.
- CI run 50485444572 completed/success؛ 7 suite با 17، 44، 11، 14، 9، 3 و 18 تست؛ مجموع 116 تست PASS؛ compile کنترل‌سنتر و موتور PAPER نیز PASS.
- کد از main read-back شد: project_document_source از git rev-parse HEAD استفاده می‌کند؛ snapshot قبل/بعد از خواندن و پیش از فراخوانی مدل/گزارش بررسی می‌شود؛ تغییر commit یا هر fingerprint باعث توقف fail-closed است.
- محدوده READ_ONLY_CONTENT اکنون صریحاً فقط مخزن/اسناد/Workflow را بدون تغییر نگه می‌دارد؛ offset و journal پیام Bale جدا و state تحویل محسوب می‌شوند. هیچ تغییر Gateway/poller یا Workflow و هیچ پیام زنده جدیدی اجرا نشد.
- وضعیت نهایی کد و CI: PASSED_WITH_EVIDENCE / MERGED / MAIN_READ_BACK / 116_TESTS_PASS. پذیرش زنده Bale و مسیر عادی tool-call همچنان OPEN است.

### ACT-20261219-DOCS-TOOL-READINESS — پیش از اقدام
- زمان UTC: 2026-12-19
- عامل: دستیار / GitHub connector
- اقدام: همگام‌سازی STATE/PLAN/CURRENT_TASK با merge PR #100 و آماده‌سازی مرحله T3 برای proof-of-connection عمومی/read-only چهار venue.
- هدف/علت: ثبت شواهد جدید ضدفراموشی بدون ادعای تکمیل آزمون زنده Bale؛ تبدیل ممیزی ابزارهای مستقل به گام‌های آماده و قابل‌سنجش برای اتصال.
- محدوده: فقط docs/STATE.md، docs/PLAN.md، docs/CURRENT_TASK.md و action_ledger.md در شاخه docs/bale-snapshot-connection-readiness-20261219; بدون کد runtime، Workflow، Gateway، secret، provider config، حساب، خرید، dispatch، PAPER یا سفارش.
- مجوز: درخواست صریح مالک برای تکمیل ضدفراموشی و آماده‌سازی اتصال ابزارها؛ این اقدام صرفاً مستنداتی/برنامه‌ریزی است. هر اتصال حساب/credential، سرویس پولی، تغییر Workflow یا اجرای PAPER همچنان نیازمند مجوز جداگانه طبق اسناد پروژه است.
- پنج سند مرجع main خوانده‌شده مستقیم از commit 7839e271691d4739c55e191f50ccb306ff44cf09:
  - PROJECT_CONTROL.md: chars=146250; blob_sha=c45e825bbf4ff4d5ebc51c448cf7ccef7c2e37e5
  - PROJECT_PLAN.md: chars=44687; blob_sha=0040c81e7a76cd1f41e2256ca7704bf9481958c4
  - docs/STATE.md: chars=3313; blob_sha=10f7061cf8acb3b57abf7882440a37bd582cb9cb
  - docs/PLAN.md: chars=4490; blob_sha=c2e68532bb4a7810c5a0df33b9357674c806c3b4
  - docs/CURRENT_TASK.md: chars=3387; blob_sha=1edf291ae3141b528ad20a9f3df0884ad4afdb7e
- وضعیت قبل: PR #100 merged؛ main=7839e271691d4739c55e191f50ccb306ff44cf09؛ STATE=42 lines؛ CI snapshot-fix=116 tests/7 suites PASS؛ live Bale acceptance OPEN.
- وضعیت: RUNNING


### ACT-20261219-CI-STATE-DATE-FIX — ثبت نتیجه و اصلاح
- محرک: CI run 50485650465 در PR #101 در test_repository_reference_documents_fit_source_read_budget شکست خورد؛ آزمون تاریخ ثابت 2026-12-18 داشت، در حالی که STATE پس از به‌روزرسانی مستندات تاریخ 2026-12-19 را ثبت می‌کرد و validator آن را برای تاریخ آزمون آینده می‌دید.
- اصلاح: تاریخ ثابت آزمون به 2026-12-19 همگام شد؛ فقط tests/test_project_control.py تغییر کرد. این اصلاح پس از مشاهده خطای CI و پیش از هر اجرای بعدی ثبت می‌شود؛ رکورد پیشینی مستقل برای این اصلاح کوچک به‌موقع ثبت نشده و این انحراف پنهان نمی‌شود.
- محدوده: یک مقدار تاریخ در تست؛ بدون تغییر runtime، Gateway، Workflow، secret، provider، account، dispatch، PAPER یا سفارش.
- اقدام بعدی: CI جدید PR #101 باید همه suiteها را PASS کند؛ تا آن زمان ادغام مستندات متوقف است.
- وضعیت: AWAITING_CI


### ACT-20261219-PR101-MERGE — پیش از اقدام
- زمان UTC: 2026-12-19
- عامل: دستیار / GitHub connector
- اقدام: squash merge کردن PR #101 برای تثبیت وضعیت ضدفراموشی و برنامه آماده‌سازی T3.
- هدف/علت: مستندات پس از PR #100 همگام شدند؛ CI نهایی run 50485717360 completed/success، هفت suite با 17، 44، 11، 14، 9، 3 و 18 تست، مجموع 116 تست PASS؛ compile کنترل‌سنتر و موتور PAPER نیز PASS. CI قبلی 50485650465 به‌علت تاریخ ثابت قدیمی در تست شکست خورد؛ اصلاح یک‌خطی تاریخ انجام و در ACT-20261219-CI-STATE-DATE-FIX شفاف ثبت شد.
- محدوده: PR #101؛ فقط docs/STATE.md، docs/PLAN.md، docs/CURRENT_TASK.md، action_ledger.md و یک تاریخ ثابت در tests/test_project_control.py؛ بدون runtime/Gateway/Workflow/secret/provider/account/dispatch/PAPER/order.
- مجوز: درخواست جاری مالک برای تکمیل ضدفراموشی و آماده‌سازی اتصال ابزارها؛ batch مستنداتی/آزمونی PR #101 روشن است؛ طبق قاعده مالک‌محور، تأیید مجدد لازم نیست.
- پنج سند مرجع main پیش از ادغام: commit=7839e271691d4739c55e191f50ccb306ff44cf09؛ PROJECT_CONTROL.md blob=c45e825bbf4ff4d5ebc51c448cf7ccef7c2e37e5؛ PROJECT_PLAN.md blob=0040c81e7a76cd1f41e2256ca7704bf9481958c4؛ docs/STATE.md blob=10f7061cf8acb3b57abf7882440a37bd582cb9cb؛ docs/PLAN.md blob=c2e68532bb4a7810c5a0df33b9357674c806c3b4؛ docs/CURRENT_TASK.md blob=1edf291ae3141b528ad20a9f3df0884ad4afdb7e.
- وضعیت: RUNNING؛ PR باید open/mergeable باشد و merge با expected_head_sha پس از بازبینی head/diff انجام شود.


#### تکمیل ACT-20261219-CI-STATE-DATE-FIX
- نتیجه: CI run 50485717360 در PR #101 پس از همگام‌سازی تاریخ ثابت تست با STATE موفق شد؛ 116 تست/7 suite PASS و compile هر دو بخش PASS.
- اصلاح یک‌خطی test_project_control.py در PR #101 ادغام شد؛ انحراف ثبت پیشینی مستقل نیز همان‌طور که رخ داد شفاف نگه داشته شد.
- وضعیت نهایی: PASSED_WITH_EVIDENCE / CI_PASS / MERGED_WITH_PR101.

#### تکمیل ACT-20261219-DOCS-TOOL-READINESS
- نتیجه: PR #101 با squash merge موفق شد؛ merge commit=1c74b6beabf1d4796c7bf3c67b05f262d713d439.
- STATE/PLAN/CURRENT_TASK از main read-back شدند: STATE=3658 chars/43 lines؛ PLAN=4413 chars؛ CURRENT_TASK=2732 chars/31 lines. PLAN زیر سقف 4500 و STATE زیر سقف 50 خط است.
- T3 برای چهار venue به‌صورت عمومی/read-only و بدون credential خصوصی مرحله‌بندی شد؛ T1 شکاف‌های ابزار مستقل را باز نگه می‌دارد. اتصال واقعی هیچ venue انجام نشده است.
- CI run 50485717360 completed/success؛ 116 تست/7 suite PASS؛ هیچ runtime، Gateway، Workflow، secret، provider، account، dispatch، PAPER یا سفارش تغییر/اجرا نشد.
- وضعیت نهایی: PASSED_WITH_EVIDENCE / MERGED / MAIN_READ_BACK / T3_READY_NOT_CONNECTED / LIVE_BALE_ACCEPTANCE_OPEN.

#### تکمیل ACT-20261219-PR101-MERGE
- نتیجه: PR #101 با squash merge موفق شد؛ merge commit=1c74b6beabf1d4796c7bf3c67b05f262d713d439؛ main read-back شد.
- CI run 50485717360 موفق؛ 116 تست/7 suite و compile کنترل‌سنتر/PAPER PASS.
- وضعیت نهایی: PASSED_WITH_EVIDENCE / MERGED / MAIN_READ_BACK.

### ACT-20261219T131911Z-671C36 — پیش از اقدام
- زمان UTC: 20261219T131911Z
- عامل: central_manager
- اقدام: provider_model_request
- هدف/علت: تحلیل درخواست و تصمیم‌گیری برای انتخاب ابزار مجاز.
- مجوز: درخواست مالک؛ بدون تغییر مخزن مگر ابزار مجاز و مجوز صریح
- محدوده: ارائه‌دهنده مدل و prompt کنترل‌شده
- ریسک/اثر: اثر محدود به عملیات ثبت‌شده؛ جزئیات باید در نتیجه درج شود.
- منبع اسناد: ref=main; commit=500ceefd884a82df325da344de6296d1598b5808
- سند: docs/STATE.md; chars=3658; sha256=ef3b6953702dd8be48db364c71650e14042ea3e7f651e616aa53fa2cc6fc3d5b
- سند: docs/PLAN.md; chars=4413; sha256=0abaf3052e62156b557e5e88271b458c7d24bbe377152a22fe70bb02fac522e6
- سند: docs/CURRENT_TASK.md; chars=2732; sha256=6811a88bc7563f3ac5cf995cf6d2d3d66e81a9ec2b6d1f6d5d4694b389370ae4
- سند: PROJECT_CONTROL.md; chars=146250; sha256=85f14603cdb88ff646a08b3372ae730b84266d57ba4b5dfd7401f955ba5a93fb
- سند: PROJECT_PLAN.md; chars=44687; sha256=e4a60778f1107694a8d8eb592686bd39df8aada335133fe6cf8705e833f94b8d
- وضعیت: RUNNING

#### تکمیل ACT-20261219T131911Z-671C36
- زمان UTC: 2026-12-19T13:19:12Z
- وضعیت نهایی: PASSED_WITH_EVIDENCE
- نتیجه: پاسخ مدل دریافت شد؛ تصمیم و ابزارهای بعدی در گزارش ثبت می‌شوند.
- مدرک: گزارش مرکز فرماندهی

### ACT-20261219T131912Z-C7B98F — پیش از اقدام
- زمان UTC: 20261219T131912Z
- عامل: central_manager
- اقدام: get_workflow_status
- هدف/علت: اجرای ابزار مجاز برای پاسخ به درخواست مالک؛ ثبت پیشینی برای قابلیت ممیزی.
- مجوز: درخواست مالک در محدوده ابزار allowlist؛ عملیات نوشتن/تغییر خارج از allowlist ممنوع
- محدوده: bale_chat.yml
- ریسک/اثر: اثر محدود به عملیات ثبت‌شده؛ جزئیات باید در نتیجه درج شود.
- منبع اسناد: ref=main; commit=500ceefd884a82df325da344de6296d1598b5808
- سند: docs/STATE.md; chars=3658; sha256=ef3b6953702dd8be48db364c71650e14042ea3e7f651e616aa53fa2cc6fc3d5b
- سند: docs/PLAN.md; chars=4413; sha256=0abaf3052e62156b557e5e88271b458c7d24bbe377152a22fe70bb02fac522e6
- سند: docs/CURRENT_TASK.md; chars=2732; sha256=6811a88bc7563f3ac5cf995cf6d2d3d66e81a9ec2b6d1f6d5d4694b389370ae4
- سند: PROJECT_CONTROL.md; chars=146250; sha256=85f14603cdb88ff646a08b3372ae730b84266d57ba4b5dfd7401f955ba5a93fb
- سند: PROJECT_PLAN.md; chars=44687; sha256=e4a60778f1107694a8d8eb592686bd39df8aada335133fe6cf8705e833f94b8d
- وضعیت: RUNNING

#### تکمیل ACT-20261219T131912Z-C7B98F
- زمان UTC: 2026-12-19T13:19:13Z
- وضعیت نهایی: PASSED_WITH_EVIDENCE
- نتیجه: {"workflow": "bale_chat.yml", "status": "in_progress", "conclusion": null, "latest_run_id": 50492210104, "event": "workflow_dispatch", "created_at": "2026-12-19T13:18:55Z", "url": "https://github.com/David212law/Price_bot/actions/runs/50492210104", "jobs": [{"name": "control", "status": "in_progress", "conclusion": null}], "workflow_level_failure_or_no_jobs": false, "recent_runs": [{"id": 50492210104, "event": "workflow_dispatch", "status": "in_progress", "conclusion": null, "created_at": "2026-12-19T13:18:55Z", "run_attempt": 1, "url": "https://github.com/David212law/Price_bot/actions/runs/50492210104"}, {"id": 50484267362, "event": "workflow_dispatch", "status": "completed", "conclusion": "success", "created_at": "2026-12-19T11:55:33Z", "run_attempt": 1, "url": "https://github.com/David212law/Price_bot/actions/runs/50484267362"}, {"id": 50478633509, "event": "workflow_dispatch", "statu
- مدرک: گزارش مرکز فرماندهی؛ هدف: bale_chat.yml

### ACT-20261219T131913Z-A62911 — پیش از اقدام
- زمان UTC: 20261219T131913Z
- عامل: central_manager
- اقدام: provider_model_request
- هدف/علت: تحلیل درخواست و تصمیم‌گیری برای انتخاب ابزار مجاز.
- مجوز: درخواست مالک؛ بدون تغییر مخزن مگر ابزار مجاز و مجوز صریح
- محدوده: ارائه‌دهنده مدل و prompt کنترل‌شده
- ریسک/اثر: اثر محدود به عملیات ثبت‌شده؛ جزئیات باید در نتیجه درج شود.
- منبع اسناد: ref=main; commit=500ceefd884a82df325da344de6296d1598b5808
- سند: docs/STATE.md; chars=3658; sha256=ef3b6953702dd8be48db364c71650e14042ea3e7f651e616aa53fa2cc6fc3d5b
- سند: docs/PLAN.md; chars=4413; sha256=0abaf3052e62156b557e5e88271b458c7d24bbe377152a22fe70bb02fac522e6
- سند: docs/CURRENT_TASK.md; chars=2732; sha256=6811a88bc7563f3ac5cf995cf6d2d3d66e81a9ec2b6d1f6d5d4694b389370ae4
- سند: PROJECT_CONTROL.md; chars=146250; sha256=85f14603cdb88ff646a08b3372ae730b84266d57ba4b5dfd7401f955ba5a93fb
- سند: PROJECT_PLAN.md; chars=44687; sha256=e4a60778f1107694a8d8eb592686bd39df8aada335133fe6cf8705e833f94b8d
- وضعیت: RUNNING

#### تکمیل ACT-20261219T131913Z-A62911
- زمان UTC: 2026-12-19T13:19:18Z
- وضعیت نهایی: PASSED_WITH_EVIDENCE
- نتیجه: پاسخ مدل دریافت شد؛ تصمیم و ابزارهای بعدی در گزارش ثبت می‌شوند.
- مدرک: گزارش مرکز فرماندهی

### ACT-20261219T131918Z-48E1C9 — پیش از اقدام
- زمان UTC: 20261219T131918Z
- عامل: central_manager
- اقدام: save_manager_report
- هدف/علت: ذخیره گزارش نهایی تحلیل مدل و ابزارها؛ ثبت پیشینی برای قابلیت ممیزی.
- مجوز: درخواست مالک؛ فقط گزارش داخلی، بدون تغییر مسیر معاملاتی
- محدوده: reports/control_center
- ریسک/اثر: اثر محدود به عملیات ثبت‌شده؛ جزئیات باید در نتیجه درج شود.
- منبع اسناد: ref=main; commit=500ceefd884a82df325da344de6296d1598b5808
- سند: docs/STATE.md; chars=3658; sha256=ef3b6953702dd8be48db364c71650e14042ea3e7f651e616aa53fa2cc6fc3d5b
- سند: docs/PLAN.md; chars=4413; sha256=0abaf3052e62156b557e5e88271b458c7d24bbe377152a22fe70bb02fac522e6
- سند: docs/CURRENT_TASK.md; chars=2732; sha256=6811a88bc7563f3ac5cf995cf6d2d3d66e81a9ec2b6d1f6d5d4694b389370ae4
- سند: PROJECT_CONTROL.md; chars=146250; sha256=85f14603cdb88ff646a08b3372ae730b84266d57ba4b5dfd7401f955ba5a93fb
- سند: PROJECT_PLAN.md; chars=44687; sha256=e4a60778f1107694a8d8eb592686bd39df8aada335133fe6cf8705e833f94b8d
- وضعیت: RUNNING

#### تکمیل ACT-20261219T131918Z-48E1C9
- زمان UTC: 2026-12-19T13:19:18Z
- وضعیت نهایی: PASSED_WITH_EVIDENCE
- نتیجه: گزارش نهایی ذخیره شد.
- مدرک: reports/control_center/20261219T131918Z_price_bot.md


### ACT-20261219T160000Z-B4E91A — پیش از اقدام
- زمان UTC: 2026-12-19T16:00:00Z
- عامل: ChatGPT / GitHub repository connector
- اقدام: fix_bale_readonly_snapshot_and_report_evidence
- هدف/علت: رفع نقص گزارش مسیر عادی LLM/tool-call که ref/commit و پنج fingerprint را در گزارش نهایی درج نمی‌کرد؛ جلوگیری از commit تغییرات مخزن برای درخواست‌های صریح READ-ONLY؛ حفظ offset/journal تحویل برای جلوگیری از replay.
- محدوده: شاخه مستقل fix/bale-readonly-snapshot-20261219؛ scripts/control_center.py، scripts/bale_gateway.py، .github/workflows/bale_chat.yml، تست‌های مرتبط و docs/STATE.md، docs/CURRENT_TASK.md، docs/PLAN.md در صورت نیاز.
- مجوز: درخواست صریح مالک در گفتگو برای حل کامل مشکلات ضدفراموشی/Bale و آماده‌سازی اتصال ابزارها؛ فقط این اصلاحات. PAPER، سفارش واقعی، secret، credential و اتصال venue ممنوع.
- ریسک/اثر: تغییر کنترل‌شده مسیر گزارش و ذخیره state؛ حفظ سیاست fail-closed، at-most-once و PAPER ONLY؛ هیچ workflow dispatch یا PAPER اجرا نمی‌شود.
- اسناد پنج‌گانه خوانده‌شده از main پیش از اقدام: PROJECT_CONTROL.md، PROJECT_PLAN.md، docs/STATE.md، docs/PLAN.md، docs/CURRENT_TASK.md؛ HEAD مبنا=1869927f7fb57374bad50b38470d26ca5b227328.
- وضعیت پیش از اقدام: APPROVED؛ فقط شاخه و PR، بدون merge تا CI و read-back.


#### نتیجه میان‌مرحله‌ای ACT-20261219T160000Z-B4E91A
- PR #102 باز شد: https://github.com/David212law/Price_bot/pull/102؛ شاخه fix/bale-readonly-snapshot-20261219.
- CI run 50493569158 روی head d7d9092e4337edd0642c5b8a2b30afced73c9c5c موفق شد؛ 7 suite و 123 تست PASS؛ compile کنترل‌سنتر و موتور PAPER PASS.
- CI اولیه run 50493495777 یک خطای نام‌گذاری متغیر در تست جدید نشان داد؛ تست اصلاح شد و run نهایی موفق ثبت شد. شکست اولیه پنهان نشده است.
- محدودیت: هنوز PR ادغام نشده؛ آزمون زنده Bale/cache پس از ادغام OPEN است. هیچ dispatch، PAPER، سفارش واقعی یا اتصال venue اجرا نشد.
- وضعیت فعلی: PASSED_WITH_EVIDENCE / PR_OPEN / WAITING_FOR_FINAL_REVIEW_AND_MERGE.


### ACT-20261219T133800Z-POST102 — پیش از همگام‌سازی اسناد پس از ادغام
- زمان UTC: 2026-12-19T13:38:00Z
- عامل: ChatGPT / GitHub repository connector
- اقدام: post_merge_document_readback_and_state_sync
- هدف/علت: ثبت نتیجه نهایی PR #102، شواهد CI و snapshot پنج سند پس از ادغام در main؛ همگام‌سازی STATE و CURRENT_TASK برای جلوگیری از باقی‌ماندن وضعیت قدیمی.
- محدوده: docs/STATE.md، docs/CURRENT_TASK.md و reports/control_center/action_ledger.md در main؛ فقط مستندات و دفتر.
- مجوز: درخواست صریح مالک برای تکمیل رفع ضدفراموشی و ادامه تا آماده‌سازی اتصال ابزارها؛ بدون dispatch/PAPER/معامله واقعی.
- منبع: PR #102، merge commit 7f354c8e94cf54603f88eb40c2a250bb31d8623f؛ CI run 50493982869 success، 123 تست/7 suite و compile PASS.
- وضعیت پیش از اقدام: APPROVED؛ main read-back شده و پنج سند از همان HEAD خوانده شده‌اند.


#### نتیجه نهایی ACT-20261219T133800Z-POST102
- PR #102 با squash merge موفق بسته شد؛ merge commit: 7f354c8e94cf54603f88eb40c2a250bb31d8623f. main پس از همگام‌سازی اسناد: c02585e7fe98596a92a6629303246b8106befa30.
- CI نهایی PR #102: run 50493982869، head=209f2ea903d89be0aa1f7dbe516f03548ac02846، conclusion=success؛ 7 suite با 17،45،14،14،9،3،21 تست (مجموع 123) و compile کنترل‌سنتر/PAPER موفق.
- main read-back از همان snapshot c02585e7fe98596a92a6629303246b8106befa30؛ پنج سند کامل خوانده شدند:
  - PROJECT_CONTROL.md: chars=146250; sha256=85f14603cdb88ff646a08b3372ae730b84266d57ba4b5dfd7401f955ba5a93fb
  - PROJECT_PLAN.md: chars=44687; sha256=e4a60778f1107694a8d8eb592686bd39df8aada335133fe6cf8705e833f94b8d
  - docs/STATE.md: chars=2841; sha256=1cd8a6d73960f2d918e6cfbef8166dce8d55e62bfd4baa8b8fede151a589289f
  - docs/PLAN.md: chars=4468; sha256=cfd24bf35e5a12ce642bf4cf5728539ac638f94efa1dbe2ce7e70d5a4e4862c5
  - docs/CURRENT_TASK.md: chars=2450; sha256=009d95534bd7dd5dd75c0a06d52aaf42e3a645bd0f81fda104b30d681e6bb1e5
- STATE=43 lines، PLAN=4468 chars، CURRENT_TASK=31 lines؛ سقف‌های اجباری رعایت شدند. docs/STATE.md و docs/CURRENT_TASK.md پس از merge به‌روزرسانی شدند.
- آخرین Bale workflow مشاهده‌شده هنوز run 50492210104 با event=workflow_dispatch و قبل از merge بود؛ هیچ Bale schedule/E2E پس از merge در فهرست فعلی دیده نشد. آزمون زنده read-only/cache همچنان OPEN است؛ CI به‌تنهایی جایگزین آن نیست.
- هیچ workflow dispatch جدید، PAPER، سفارش واقعی، secret/credential یا اتصال venue اجرا نشد.
- نتیجه: MERGED / CI_PASS / MAIN_READBACK_PASS / LIVE_BALE_E2E_OPEN / READY_FOR_PUBLIC_READ_ONLY_T3.


### ACT-20261219T140000Z-T3-RUNTIME-READBACK — پیش از ثبت شواهد اتصال عمومی
- زمان UTC: 2026-12-19T14:00:00Z
- عامل: ChatGPT / GitHub repository connector
- اقدام: verify_existing_public_venue_connections_and_update_status_docs
- هدف/علت: بررسی شواهد واقعی runtime موجود برای چهار venue و تفکیک اتصال عمومی GitHub Actions از اتصال مستقیم ChatGPT؛ جلوگیری از ادعای اشتباه «هیچ اتصال زنده‌ای وجود ندارد» یا «T3 کامل شده است».
- محدوده: فقط read-only GitHub GET و به‌روزرسانی مستندات PROJECT_PLAN.md، docs/STATE.md، docs/CURRENT_TASK.md و action_ledger.md؛ بدون تغییر کد/Workflow، dispatch، PAPER یا اتصال حساب.
- مجوز: درخواست صریح مالک برای ادامه تا اتصال ابزارها؛ محدوده محدود به شواهد عمومی موجود و مستندسازی.
- شواهد اولیه: run 50447741320 success (2026-12-19 05:14Z)؛ P2 branch work/p2-data-integrity-2026-12-11، head ba1c5fe2369bb4fce3d3927323962f9f45beb3bb؛ CI run 48865483217 success.
- وضعیت پیش از اقدام: APPROVED; read-only evidence review.


#### نتیجه ACT-20261219T140000Z-T3-RUNTIME-READBACK
- Run 50447741320 (2026-12-19 05:14Z) موفق بود؛ artifact 17293512050 شامل summaryهای live-public 4h برای Aster BTC/B2، Hyperliquid BTC/ETH/XYZ-ANT، KuCoin BTC/XRP/SOL و Wallex BTCTMN بود. Aster/Hyperliquid/KuCoin هرکدام 1500 candle برای بازارهای اصلی داشتند؛ Wallex نیز 1500 candle گزارش کرد.
- هشدار main runtime: Wallex آخرین candle=2026-12-19T05:00Z در summary ساخته‌شده 05:16Z و fee_model source=wallex_fee_proxy_or_user_override با taker_fee_per_side=0.0006؛ این bar ممکن است ناقص/ناهم‌تراز باشد و fee تأییدشده نیست.
- P2 branch قدیمی run 48865483217 success؛ artifact 16563873795: Aster/Hyperliquid/KuCoin spot+futures چهار بازار 1500 candle، gap=0، misalignment=0 و fee metadata verified؛ Wallex دو بازار هرکدام 481 candle پیوسته، یک gap تاریخی 8h، 1019 candle trim، 2 unresolved gap recovery؛ fee و volume unit UNVERIFIED؛ 0 data failure. نتیجه فقط PASS_WITH_WARNINGS و شاخه ادغام نشده.
- P2 refresh branch work/p2-data-integrity-2026-12-19 با head b2e731f294b28198b44a737a38a6d617e845a01e ایجاد شد؛ workflow پس از push اجرا نشد، پس این branch UNTESTED است و به‌عنوان PASS گزارش نمی‌شود.
- Windsor.ai Yahoo Finance connector account 2141 (BTC-USD,ETH-USD) موجود بود؛ read-only query: 1660 rows، 830 برای هر نماد، 829 close معتبر برای هر نماد، data_fetched_at=2026-12-19T13:48:06Z، cache_age خالی. خروجی timestamp هر bar را نشان نداد؛ cross-check دقیق timestamp-aligned هنوز OPEN است. force_refresh در plan فعلی پشتیبانی نشد، اما pull عادی fresh بود.
- وضعیت اتصال: public data retrieval از GitHub Actions runtime برای چهار venue ثابت شد؛ Yahoo reference feed نیز متصل و قابل خواندن است. این به معنی ChatGPT-native connector یا پذیرش کامل T3 نیست.
- اسناد main در snapshot پیش از این ثبت: HEAD=55298ded840a0353731a85f52afe194090c4a67c؛ پنج سند کامل خوانده شدند:
  - PROJECT_CONTROL.md: chars=146250; sha256=85f14603cdb88ff646a08b3372ae730b84266d57ba4b5dfd7401f955ba5a93fb
  - PROJECT_PLAN.md: chars=44905; sha256=335537477b53a4320fd2f87764963766837d810c1cf25a3151248fb0e124c87c
  - docs/STATE.md: chars=3555; sha256=ea567aca71958c36646a528cbf22dc97709e96e2e528d98d234f4c224f14a940
  - docs/PLAN.md: chars=4468; sha256=cfd24bf35e5a12ce642bf4cf5728539ac638f94efa1dbe2ce7e70d5a4e4862c5
  - docs/CURRENT_TASK.md: chars=3063; sha256=0977a6f68abe013174e48a8b7eb70a37c36eb1dc13404a35b1885d0c07f201f5
- نتیجه: BASIC_PUBLIC_CONNECTIVITY_PASS / P2_PASS_WITH_WARNINGS / YAHOO_READ_ONLY_FEED_PASS / T3_FULL_OPEN / WALLEX_NOT_ACCEPTED / LIVE_BALE_E2E_OPEN.
- هیچ dispatch، PAPER جدید، سفارش واقعی، secret، credential یا اتصال حساب انجام نشد.


### ACT-20261220-MANAGER-FIRST-FREEZE — پیش از اقدام
- زمان UTC: 2026-12-20؛ عامل: ChatGPT / GitHub repository connector.
- محرک: دستور صریح مالک برای توقف گردش‌کارهای خطادار، آرشیو بخش‌های نامناسب، نگهداری غیرفعال اجزای قابل‌بازیابی و ایجاد مدیر اجرایی پیش از اتصال ابزارها.
- گیت پنج‌سندی main پیش از اقدام: PASS؛ HEAD=da95ad7a06c8f1772dc1c4ccc81a083b226f93b1؛ PROJECT_CONTROL.md=1bc5796238c1f689294a7dae1cf530b80e63a261؛ PROJECT_PLAN.md=d69c1d1939454d1fbba2b188a9a1b5cb554223d0؛ docs/STATE.md=be5bcd9552b35a34457312f11b17f461b3974862؛ docs/PLAN.md=6b002c40f5f81689b8000272c418457c8f88361a؛ docs/CURRENT_TASK.md=622e2fdaad757bd34468ae67bb83f52d15c9e5fa.
- هدف: توقف امن همه workflowهای فعال غیرمدیر، آرشیو دستیار Groq خطادار و حفظ کدهای پایه قابل‌بازیابی؛ بدون حذف دائمی.
- محدوده پیشنهادی: انتقال workflowهای ai-review.yml، automated_regime_paper.yml، bale_schedule_watchdog.yml، control_center_tests.yml و groq_no_tools_check.yml به .github/workflows/_disabled/؛ انتقال scripts/groq_agent.py به archive/disabled_agents/groq_agent.py؛ حفظ .github/workflows/bale_chat.yml در مسیر فعلی با وضعیت disabled_manually و حفظ scripts/control_center.py، scripts/project_control.py، scripts/bale_gateway.py، کد PAPER، تست‌ها و اسناد.
- وضعیت فعلی پیش از اقدام: ai-review.yml و bale_chat.yml در GitHub disabled_manually؛ automated_regime_paper.yml، bale_schedule_watchdog.yml، control_center_tests.yml و groq_no_tools_check.yml فعال بودند. اتوماسیون ChatGPT قبلی نیز paused بود.
- مدیر اجرایی: اتوماسیون موجود به «مدیر اجرایی Price_bot» بازتعریف و با موفقیت ذخیره شد؛ is_enabled=false / paused. این مدیر هنوز اجرا نشده و هیچ ابزار جدیدی متصل نشده است.
- مجوز مالک: درخواست صریح همین گفتگو برای غیرفعال‌سازی همه گردش‌کارها و آرشیو بخشی از آن‌ها؛ این PR فقط انتقال قابل‌بازیابی workflowها/اسکریپت خطادار است.
- ریسک/کنترل: با انتقال workflowها به _disabled، اجرای زمان‌بندی‌شده متوقف می‌شود؛ CI خودکار نیز تا بازگرداندن control_center_tests.yml غیرفعال می‌ماند. هیچ secret/credential/permission/account/branch protection/cost تغییر نمی‌کند؛ هیچ dispatch/PAPER/trading/live action انجام نمی‌شود.
- وضعیت پیش از اقدام: APPROVED/RUNNING؛ شاخه مستقل ساخته شد؛ تغییر هنوز روی main اعمال نشده و تا merge شدن PR هیچ ادعای توقف کامل نمی‌شود.


#### نتیجه آماده‌سازی مدیر و آرشیو — ACT-20261220-MANAGER-FIRST-FREEZE
- مدیر اجرایی ChatGPT با موفقیت به‌عنوان «مدیر اجرایی Price_bot» بازتعریف و ذخیره شد؛ وضعیت PAUSED باقی ماند. هیچ اجرای زمان‌بندی‌شده یا اتصال ابزار جدید انجام نشد.
- در شاخه مستقل `ops/freeze-and-archive-20261220`، workflowهای ai-review.yml، automated_regime_paper.yml، bale_schedule_watchdog.yml، control_center_tests.yml و groq_no_tools_check.yml به `.github/workflows/_disabled/` منتقل شدند؛ `scripts/groq_agent.py` به `archive/disabled_agents/groq_agent.py` منتقل شد. READMEهای راهنمای بازیابی و سند `docs/EXECUTIVE_MANAGER.md` افزوده شدند.
- `.github/workflows/bale_chat.yml` و کدهای `scripts/control_center.py`، `scripts/project_control.py`، `scripts/bale_gateway.py`، موتور PAPER، تست‌ها و secrets دست‌نخورده‌اند. Bale در GitHub همچنان disabled_manually است.
- تغییرات هنوز فقط روی شاخه PR هستند؛ تا merge، چهار workflow فعال قبلی در main ممکن است همچنان اجرا شوند. این مرحله را توقف کامل main گزارش نکنید.
- محدودیت عملیاتی: اتصال GitHub این نشست فقط عملیات GET برای وضعیت Workflow را ارائه می‌دهد و endpoint مستقیم disable workflow در دسترس نبود؛ بنابراین توقف سایر Workflowها از مسیر PR و انتقال به پوشه غیرفعال آماده شد.
- CI روی PR باید قبل از ادغام بررسی شود؛ چون control_center_tests.yml نیز منتقل شده، پس از ادغام CI عادی تا بازگرداندن آن در مرحله بعد غیرفعال خواهد بود.
- هیچ workflow dispatch، rerun، PAPER، معامله واقعی، secret، permission، account، خرید یا هزینه‌ای انجام نشد.
- وضعیت اقدام: PR آماده بازبینی؛ توقف نهایی main تا ادغام و read-back نهایی OPEN.


#### اصلاح محدوده CI در PR — ACT-20261220-MANAGER-FIRST-FREEZE
- بازبینی PR نشان داد هیچ check خودکاری روی head اولیه ثبت نشده است؛ برای حفظ گیت کیفیت، `control_center_tests.yml` از پوشه _disabled به ریشه بازگردانده شد تا فقط روی pull_request و workflow_dispatch اجرا شود؛ schedule ندارد و عامل اجرایی/معاملاتی نیست.
- در نتیجه، چهار workflow اجرایی `ai-review.yml`، `automated_regime_paper.yml`، `bale_schedule_watchdog.yml` و `groq_no_tools_check.yml` به _disabled منتقل شده‌اند؛ `bale_chat.yml` نیز در ریشه و disabled_manually باقی می‌ماند.
- فایل‌های کد Groq خطادار همچنان در archive/disabled_agents نگهداری می‌شوند؛ هیچ کد اجرایی جدیدی اضافه نشده است.
- این اصلاح برای حفظ CI روی PR انجام شد؛ هنوز هیچ workflow dispatch یا PAPER اجرا نشده است.


### ACT-20261220-HEALTH-INVENTORY-ALIGNMENT — پیش از اقدام
- محرک: CI run 50613541617 در PR #109 پس از موفقیت checkout/setup/dependency install و compile، در test_health_monitor شکست خورد.
- علت شواهددار: health_monitor.py و regression tests هنوز پنج workflow قدیمی را در ریشه لازم می‌دانند؛ سه workflow منتقل‌شده (bale_schedule_watchdog.yml، groq_no_tools_check.yml و automated_regime_paper.yml) باعث FileNotFoundError و mismatch در EXPECTED_WORKFLOWS شدند. CI run: https://github.com/David212law/Price_bot/actions/runs/50613541617.
- هدف: همسان‌سازی Health Monitor، regression tests، README و WORKFLOW_CATALOG با ساختار manager-first freeze؛ حفظ fail-closed بودن و الزام وجود فایل‌های آرشیوی.
- محدوده: scripts/health_monitor.py، tests/test_health_monitor.py، README.md، docs/WORKFLOW_CATALOG.md، PROJECT_CONTROL.md، docs/CURRENT_TASK.md و action_ledger؛ فقط inventory/validation و مستندات. هیچ workflow/secret/permission/account/trading logic تغییر دیگری ندارد.
- مجوز مالک: دستور صریح همین گفتگو برای توقف workflowها و آرشیو قابل‌بازیابی؛ اصلاح کوچک لازم برای حفظ آزمون سلامت و کنترل ساختار.
- ریسک/کنترل: EXPECTED_WORKFLOWS به دو فایل ریشه (Bale نگهداری‌شده و CI PR/manual) محدود می‌شود؛ آرشیوها جداگانه الزام وجود خواهند داشت؛ هیچ schedule/dispatch/PAPER اجرا نمی‌شود. CI باید دوباره PASS شود؛ در غیر این صورت merge ممنوع.
- گیت پنج‌سندی main پیش از اقدام: PASS؛ HEAD=da95ad7a06c8f1772dc1c4ccc81a083b226f93b1؛ PROJECT_CONTROL.md=1bc5796238c1f689294a7dae1cf530b80e63a261; PROJECT_PLAN.md=d69c1d1939454d1fbba2b188a9a1b5cb554223d0; docs/STATE.md=be5bcd9552b35a34457312f11b17f461b3974862; docs/PLAN.md=6b002c40f5f81689b8000272c418457c8f88361a; docs/CURRENT_TASK.md=622e2fdaad757bd34468ae67bb83f52d15c9e5fa.
- وضعیت پیش از اقدام: PR #109 باز؛ run 50613541617 FAILED در 3 خطای missing workflow و 1 خطای inventory؛ هیچ ادغام انجام نشده است.


#### نتیجه همسان‌سازی Health Monitor و CI — ACT-20261220-HEALTH-INVENTORY-ALIGNMENT
- پس از شواهد run 50613541617، موجودی workflow در `scripts/health_monitor.py` به دو فایل ریشه محدود شد: `bale_chat.yml` (نگهداری‌شده/disabled_manually) و `control_center_tests.yml` (PR/manual CI بدون schedule). چهار workflow عملیاتی در `ARCHIVED_WORKFLOWS` تعریف و وجود مسیر آرشیو آن‌ها به‌صورت fail-closed بررسی می‌شود.
- مسیر PAPER workflow در Health Monitor به نسخه آرشیوی منتقل شد؛ کد PAPER و کدهای پایه حذف نشده‌اند.
- regression tests برای inventory دو فایل ریشه، وجود workflowهای آرشیوی، مسیرهای صحیح Groq/Watchdog و تطابق README و WORKFLOW_CATALOG به‌روزرسانی شدند.
- README، docs/WORKFLOW_CATALOG.md، PROJECT_CONTROL.md، docs/STATE.md و docs/CURRENT_TASK.md با تصمیم manager-first و وضعیت freeze هم‌راستا شدند؛ سند docs/EXECUTIVE_MANAGER.md حفظ شد.
- run 50613541617 شکست اولیه را با سه FileNotFoundError و یک inventory mismatch ثبت کرد؛ تغییرات فوق برای رفع همان علت انجام شد. CI مجدد روی head جدید هنوز در انتظار نتیجه است؛ ادغام ممنوع تا PASS کامل.
- هیچ provider API، secret، permission، حساب، workflow dispatch، PAPER یا معامله واقعی اجرا/تغییر نشد.
- وضعیت اقدام: اصلاحات روی شاخه PR #109 ثبت شد؛ تأیید نهایی هنوز OPEN است.


### ACT-20261220-POST-MERGE-VERIFICATION — پیش از اقدام
- هدف: ثبت نتیجه نهایی ادغام PR #109 و همسان‌سازی خلاصه وضعیت/کار جاری با main؛ فقط اسناد و دفتر اقدامات.
- main پس از ادغام: HEAD=c8fe5d325baed7a19bc8e80daa224a7e074716c5; PR #109 merged؛ merge commit=c8fe5d325baed7a19bc8e80daa224a7e074716c5.
- CI پذیرش: run 50613902821 روی کد و تست‌های نهایی PASS؛ runهای 50613541617 و 50613881382 شکست‌های میانی بودند و با اصلاح inventory/path برطرف شدند.
- وضعیت GitHub پس از merge: bale_chat.yml=disabled_manually؛ control_center_tests.yml=active (PR/manual, no schedule)؛ ai-review.yml، automated_regime_paper.yml، bale_schedule_watchdog.yml و groq_no_tools_check.yml در API وضعیت deleted دارند چون فایل‌هایشان از ریشه workflows منتقل شده‌اند؛ محتوای آن‌ها در _disabled محفوظ است. scripts/groq_agent.py در archive/disabled_agents محفوظ است.
- مدیر اجرایی ChatGPT با عنوان «مدیر اجرایی Price_bot» پیکربندی و PAUSED است؛ هیچ ابزار برنامه‌نویس/بازبین جدیدی متصل یا آزموده نشده است.
- گیت پنج‌سندی main پیش از اقدام: PASS؛ PROJECT_CONTROL.md=026a607c48dfb50fccbf634abc201fd41eb59f0a; PROJECT_PLAN.md=d69c1d1939454d1fbba2b188a9a1b5cb554223d0; docs/STATE.md=d02b98df3cf516ee5621fccc0548c1a11945e59f; docs/PLAN.md=6b002c40f5f81689b8000272c418457c8f88361a; docs/CURRENT_TASK.md=453bdb7f89962f0c89d731ed8efdb0f1311d6676.
- محدوده: docs/STATE.md، docs/CURRENT_TASK.md و action_ledger؛ هیچ کد، workflow، secret، permission، account، branch protection یا هزینه تغییر نمی‌کند؛ هیچ dispatch/PAPER/trading اجرا نمی‌شود.


#### نتیجه نهایی توقف و سامان‌دهی — ACT-20261220-POST-MERGE-VERIFICATION
- PR #109 با squash merge در main ادغام شد؛ commit نهایی: `c8fe5d325baed7a19bc8e80daa224a7e074716c5`.
- پس از ادغام، پنج سند مرجع از main دوباره خوانده شدند و همگی غیرخالی/قابل‌خواندن بودند. HEAD main در زمان بررسی: `c8fe5d325baed7a19bc8e80daa224a7e074716c5`.
- موجودی ریشه `.github/workflows/`: فقط `bale_chat.yml` و `control_center_tests.yml` به‌علاوه پوشه _disabled. وضعیت GitHub: Bale=`disabled_manually`؛ Control Center Tests=`active` فقط برای PR/manual و بدون schedule.
- API GitHub وضعیت چهار workflow منتقل‌شده را `deleted` نشان می‌دهد چون دیگر در ریشه workflows نیستند؛ فایل‌های ai-review، automated_regime_paper، bale_schedule_watchdog و groq_no_tools_check در `.github/workflows/_disabled/` حفظ شده‌اند. فایل `scripts/groq_agent.py` نیز در `archive/disabled_agents/` موجود است.
- CI پذیرش run `50613902821` روی کد و تست‌های نهایی PASS شد؛ compile کنترل‌سنتر، compile موتور پژوهش و unit tests موفق بودند. دو شکست میانی با اصلاح مسیر archive/inventory رفع شدند.
- اتوماسیون ChatGPT «مدیر اجرایی Price_bot» ذخیره و PAUSED است؛ هنوز اجرا نشده و هیچ ابزار برنامه‌نویس/بازبین جدیدی متصل یا آزموده نشده است.
- مدیر اجرایی ابتدا تثبیت می‌شود؛ سپس ابزارها یک‌به‌یک و فقط با سهمیه رایگان متصل می‌شوند. Bale، PAPER engine، کدهای کنترل‌سنتر و اسناد اصلی حذف/بازنویسی نشده‌اند.
- هیچ workflow_dispatch، rerun، PAPER run، معامله واقعی، برداشت، انتقال وجه، secret، permission، account، branch protection، خرید یا هزینه‌ای تغییر/اجرا نشد.
- وضعیت نهایی: FREEZE VERIFIED؛ مدیر PAUSED؛ CI guard تنها workflow فعال؛ آرشیو قابل‌بازیابی؛ اتصال ابزارها مرحله بعد و هنوز انجام‌نشده است.


## ACT-20261220-ARCHIVE-BALE-AND-SIMPLIFY-MANAGER — پیش از اقدام
- زمان: 2026-12-20
- عامل: ChatGPT / GitHub connector
- محرک: درخواست صریح مالک برای غیرفعال‌سازی کامل و آرشیو ایجنت Bale و ساخت مدیر اجرایی ساده و بدون کدنویسی مطابق گزارش دستیار.
- هدف/علت: حذف مسیر اجرایی Bale از گردش‌کارهای فعال، نگهداری نسخه قابل‌بازیابی اجزا در آرشیو، و تبدیل مدیر اجرایی به هماهنگ‌کننده ChatGPT Automation بدون کدنویسی اختصاصی.
- محدوده: شاخه مستقل ops/archive-bale-and-no-code-manager-20261220؛ آرشیو workflow و gateway و آزمون‌های اختصاصی Bale؛ stub غیرفعال بدون polling/network؛ به‌روزرسانی Health Monitor، آزمون‌ها و اسناد وضعیت/مدیر/کاتالوگ/دفتر. هیچ معامله یا PAPER اجرا نمی‌شود.
- مجوز: درخواست مستقیم مالک در این گفتگو؛ این اقدام خارج از تفویض نگهداری قبلی است و فقط در همین محدوده مجاز است.
- ریسک: تغییر inventory و تست‌های وابسته؛ کاهش ریسک با آرشیو قابل‌بازیابی، stub بدون شبکه، CI PR و عدم ادغام تا PASS.
- پیش‌بررسی: پنج سند از main در snapshot HEAD=f20da4525c206e5b0b7f4dbe06421cc5b5da7ba4 خوانده شدند. SHAها: PROJECT_CONTROL.md=026a607c48dfb50fccbf634abc201fd41eb59f0a; PROJECT_PLAN.md=d69c1d1939454d1fbba2b188a9a1b5cb554223d0; docs/STATE.md=5ce3ae140999cfc3f63b181cbeb660bc50e6374c; docs/PLAN.md=6b002c40f5f81689b8000272c418457c8f88361a; docs/CURRENT_TASK.md=46fa055c6f28b2dd6bcf08ed1e1d930c18206ee2.
- وضعیت قبل: bale_chat.yml هنوز در .github/workflows است ولی GitHub آن را disabled_manually گزارش کرده؛ scripts/bale_gateway.py و tests/test_bale_gateway.py فعال در مسیرهای اصلی هستند؛ ChatGPT Automation مدیر اجرایی PAUSED است.
- پس‌بررسی: در انتظار اجرای تغییرات و CI؛ هنوز هیچ جزء Bale در main جابه‌جا نشده است.


## ACT-20261220-ARCHIVE-BALE-AND-SIMPLIFY-MANAGER — پس از اقدام در شاخه کاری
- شاخه: ops/archive-bale-and-no-code-manager-20261220؛ مبنای main: f20da4525c206e5b0b7f4dbe06421cc5b5da7ba4.
- مدیر ChatGPT Automation به «مدیر اجرایی ساده Price_bot» تغییر نام یافت؛ prompt بدون کدنویسی اختصاصی، فقط هماهنگی/برنامه‌ریزی/گزارش، عدم نوشتن در ریپو، عدم اجرای workflow/PAPER و PAUSED ذخیره شد.
- workflow اصلی Bale، پیاده‌سازی Gateway، تست اختصاصی و state در archive/disabled_agents/bale/ کپی شدند؛ workflow و تست و state از مسیرهای اصلی حذف شدند. scripts/bale_gateway.py با stub بی‌اثر جایگزین شد که فقط helper تقسیم گزارش را برای سازگاری تست قدیمی نگه می‌دارد و هیچ شبکه/credential/polling ندارد.
- Health Monitor از inventory فعال Bale حذف شد؛ ارسال اعلان Bale حذف شد؛ فقط CI guard در فهرست workflow فعال قرار گرفت.
- آزمون CI نهایی و ادغام هنوز در انتظار بررسی PR هستند؛ هیچ dispatch/PAPER/معامله واقعی/secret/permission/account تغییر نکرده است.


### ACT-20261220-ARCHIVE-BALE-AND-SIMPLIFY-MANAGER — نتیجه آزمون نخست و اصلاح
- CI run 50662222317 در مرحله unit tests شکست خورد؛ compile کنترل‌سنتر و PAPER موفق بودند.
- علت دقیق: test_project_control.py تاریخ مرجع آزمون را 2026-12-19 ثابت کرده بود، در حالی که STATE مطابق تاریخ واقعی این اقدام 2026-12-20 شده بود؛ گیت ضدفراموشی به‌درستی تاریخ STATE را در آینده نسبت به تاریخ آزمون تشخیص داد.
- اصلاح محدود: تاریخ مرجع همان تست به 2026-12-20 همسان شد؛ هیچ گیت یا قاعده ضدفراموشی تضعیف نشد. کاتالوگ workflow نیز بازنویسی شد تا آرشیو و یک Workflow فعال را دقیق نشان دهد.
- CI مجدد هنوز در انتظار است؛ ادغام ممنوع تا PASS کامل.


### ACT-20261220-ARCHIVE-BALE-AND-SIMPLIFY-MANAGER — اصلاح دوم CI
- CI run 50662310709 نیز در test_project_control.py شکست خورد؛ تاریخ آزمون با STATE هم‌تراز شد اما بازنویسی STATE باعث حذف دو عبارت اجباری ایمنی شده بود.
- اصلاح محدود: عبارت‌های دقیق «هیچ معامله واقعی مجاز نیست» و «فقط سبد رژیم جاری فعال باشد» به بخش قواعد حیاتی STATE بازگردانده شدند؛ هیچ قاعده‌ای تضعیف نشد.
- CI جدید باید روی آخرین head اجرا و PASS کامل شود؛ تا آن زمان ادغام انجام نمی‌شود.


### ACT-20261220-ARCHIVE-BALE-AND-SIMPLIFY-MANAGER — نتیجه نهایی پس از ادغام
- PR #112 با squash merge در main ادغام شد: https://github.com/David212law/Price_bot/pull/112
- Merge commit: afd0861a046060aa440d16e0039dd2b9f4aa7b60.
- CI نهایی روی آخرین head پیش از ادغام: run 50662384064، conclusion=success؛ compile کنترل‌سنتر و PAPER موفق؛ 106 تست در هفت suite PASS (17، 45، 0، 14، 9، 3، 18).
- پس از ادغام، HEAD main و پنج سند مرجع دوباره خوانده شدند؛ پنج سند موجود و غیرخالی‌اند. موجودی ریشه .github/workflows فقط control_center_tests.yml است.
- پنج جزء Bale در archive/disabled_agents/bale/ موجودند: workflow، gateway اصلی، watchdog، state و تست اختصاصی. scripts/bale_gateway.py فقط stub بی‌اثر است. هیچ Bale polling/notification path فعال نیست.
- مدیر ChatGPT Automation با عنوان «مدیر اجرایی ساده Price_bot» پیکربندی و PAUSED است؛ هیچ ابزار برنامه‌نویس/بازبین جدیدی متصل نشده است.
- هیچ Secret، credential، permission، حساب، branch protection، PAPER، معامله واقعی، سفارش، برداشت، انتقال وجه یا هزینه‌ای تغییر/اجرا نشد.
- نتیجه: Bale در main آرشیو شد؛ مدیر بدون کدنویسی آماده اما متوقف است؛ گام بعدی پس از تأیید مالک، ارزیابی و اتصال مرحله‌ای ابزارهای آماده رایگان است.


## ACT-20261220-DISABLE-RESIDUAL-BALE-TRANSPORT — پیش از اقدام
- عامل: ChatGPT / GitHub connector؛ شاخه مستقل ops/disable-residual-bale-transport-20261220.
- محرک: پس از آرشیو PR #112، جست‌وجوی read-only کد نشان داد scripts/trade_reporting_agent.py هنوز تابع ارسال مستقیم Bale دارد؛ این تابع با workflow آرشیوشده فراخوانی خودکار نمی‌شود، اما مسیر بالقوه ارسال باقی مانده است.
- هدف: fail-closed کردن transport Bale در helper گزارش PAPER، بدون حذف منطق تولید گزارش یا تغییر PAPER.
- محدوده: فقط scripts/trade_reporting_agent.py، تست مستقیم عدم شبکه، و اسناد وضعیت/کنترل/مدیر/دفتر.
- مجوز: درخواست مستقیم مالک برای غیرفعال‌سازی کامل ایجنت Bale؛ این تغییر تکمیلی در همان محدوده است.
- ریسک/کنترل: حفظ report builder؛ تابع ارسال پیش‌فرض به خطای صریح disabled تبدیل می‌شود؛ تست تضمین می‌کند هیچ urlopen/network رخ ندهد.
- پنج سند مرجع از main در snapshot HEAD=1bc4599957365ddb61f8a8e08cd2c5a06bfde944 خوانده شدند. SHAها: PROJECT_CONTROL.md=ced95abd536c97bf18de498e2118c9b8c6a0c95e; PROJECT_PLAN.md=d69c1d1939454d1fbba2b188a9a1b5cb554223d0; docs/STATE.md=913dfa95b19e0a98641fc26c050fe913449cc4e3; docs/PLAN.md=84214b56b07d587fe113279f784f478af7491803; docs/CURRENT_TASK.md=341adf6a45e1cc863bf42ff122e09888782e1acc.
- هیچ secret/credential خوانده نمی‌شود؛ هیچ Workflow/PAPER/معامله اجرا نمی‌شود.


### ACT-20261220-DISABLE-RESIDUAL-BALE-TRANSPORT — نتیجه نهایی پس از ادغام
- PR #113 با squash merge در main ادغام شد: https://github.com/David212law/Price_bot/pull/113
- Merge commit: 28dd9c21146c7d163177504d457fd614f76a45ae.
- CI run 50662664130 روی head نهایی پیش از ادغام PASS؛ compile کنترل‌سنتر و PAPER موفق و unit tests موفق.
- بررسی read-back main: تابع bale_send در scripts/trade_reporting_agent.py فقط خطای «Bale transport is disabled and archived» می‌دهد؛ هیچ credential یا HTTP call ندارد. تست regression نیز urlopen را mock کرده و عدم شبکه را اثبات می‌کند.
- Health Monitor فاقد BALE_BOT_TOKEN و تابع ارسال Bale است؛ scripts/bale_gateway.py فقط stub بی‌اثر است؛ workflowهای Bale در archive/disabled_agents/bale/ نگهداری می‌شوند.
- پس از PR #113، تنها workflow ریشه control_center_tests.yml است؛ مدیر اجرایی ساده همچنان PAUSED است.
- نتیجه: هیچ مسیر اجرایی یا transport فعال Bale باقی نمانده؛ نسخه‌های قدیمی فقط برای بازیابی در archive محفوظ‌اند. هیچ Workflow/PAPER/معامله واقعی/سفارش/برداشت/تغییر حساب/هزینه اجرا یا تغییر نکرد.


## ACT-20261222-OWNER-AUTHORIZED-ASSISTANT-PULLFROG — پیش از اقدام
- زمان: 2026-12-22 UTC
- عامل: ChatGPT / GitHub connector
- محرک و مجوز صریح مالک: مالک دستور داده است اهداف جدید تکمیل دستیار خودکار Price_bot و راه‌اندازی Pullfrog در اسناد ثبت شوند، قواعد متعارض قبلی اصلاح شوند و برای مراحل عادی درخواست مجوز تکراری مطرح نشود.
- هدف: اصلاح حاکمیت و برنامه پروژه برای بازیابی امن اسناد منقضی، سپس تکمیل مرحله‌ای دستیار کم‌کدنویسی با Groq/Qwen و Pullfrog.
- محدوده این اقدام: فقط اسناد حاکمیتی/برنامه‌ای و دفتر اقدامات؛ شاخه کاری مستقل `ops/owner-authorized-assistant-pullfrog-20261222` بر پایه main. تغییرات ابتدا در PR؛ هیچ ادغام به main در این اقدام انجام نمی‌شود.
- تغییرات برنامه‌ریزی‌شده: تعریف مسیر بازیابی مجاز با دستور صریح مالک؛ ثبت هدف‌های Groq/Qwen/Pullfrog؛ اصلاح وضعیت قدیمی Bale؛ تعیین محدودیت‌های رایگان/عدم پرداخت و امنیت.
- ریسک/کنترل: اصلاح قواعد انقضا نباید به معنی نادیده‌گرفتن سند نامعتبر، تعارض حل‌نشده یا نبود مجوز باشد؛ بازیابی فقط با اختیار صریح مالک، ثبت ledger، بازخوانی همه پنج سند و تطبیق snapshot/fingerprints انجام می‌شود. هیچ secret خوانده/چاپ نمی‌شود؛ هیچ خرید/پرداخت، اتصال حساب صرافی، PAPER یا معامله واقعی انجام نمی‌شود؛ merge همچنان نیازمند مجوز صریح و CI موفق است.
- وضعیت پیش از اقدام: main دارای STATE با تاریخ اعتبار 2026-12-21 و دستور توقف مطلق در انقضا بود؛ مالک اکنون صریحاً اصلاح همین قاعده و ثبت برنامه جدید را مجاز کرده است. Bale آرشیو است؛ Groq در main آرشیو است؛ PRهای قبلی #114 و #108 طبق شواهد قبلی باز/ادغام‌نشده‌اند و باید دوباره بررسی شوند، نه اینکه فرض موفقیت شوند.
- پس‌بررسی: در انتظار اعمال تغییرات اسناد و بازخوانی آن‌ها در همین شاخه.


### ACT-20261222-OWNER-AUTHORIZED-ASSISTANT-PULLFROG — نتیجه پس از اقدام اسنادی
- شاخه کاری: `ops/owner-authorized-assistant-pullfrog-20261222`؛ بر پایه main.
- اسناد به‌روزرسانی‌شده: PROJECT_CONTROL.md، PROJECT_PLAN.md، docs/STATE.md، docs/PLAN.md، docs/CURRENT_TASK.md و AGENTS.md.
- پروتکل بازیابی اضافه شد: انقضای STATE به‌تنهایی مانع مستندسازیِ بازیابیِ صریحاً مجازشده توسط مالک نیست؛ ledger پیشینی، شاخه مستقل، خواندن پنج سند، حل تعارض، read-back و fingerprint الزامی است. تا پایان بازیابی، workflow اجرایی/provider/PAPER ممنوع.
- هدف جدید دستیار کم‌کدنویسی و Pullfrog ثبت شد؛ Groq آرشیوی، Qwen plan/read-only، Pullfrog محدود read-only در شروع، quota رایگان و توقف امن، و الزام OAuth/App توسط مالک ثبت شد.
- تعارض Bale اصلاح شد: Bale آرشیو و غیرفعال است؛ متن قدیمی حفظ poller فعال superseded شد.
- docs/STATE.md اکنون 42 خط است (حداکثر مجاز 50) و تاریخ بازبینی 2026-12-22 با اعتبار تا 2026-12-29 درج شد.
- Commitهای فایل‌ها:
  - PROJECT_CONTROL.md: 23961feb836db5c29f34fa1770361cd56258ccb7
  - PROJECT_PLAN.md: 202dfd0c8e9fd522794e64c5cf03f4721edf7d4e
  - docs/STATE.md: ac274470b464618fecef58539b81796e86a71d27
  - docs/PLAN.md: f90e94982af7eba31dadaaddd8a1c8ae5055c234
  - docs/CURRENT_TASK.md: 41473a16dd9a0268951cda41af7ba9557510527a
  - AGENTS.md: e58b83210951228884e6943010328125398a2082
- محدودیت: این تغییرات فقط روی شاخه کاری هستند؛ هنوز PR ساخته نشده/ادغام نشده و هیچ provider، Pullfrog، workflow اجرایی یا OAuth نصب/اجرا نشده است. هیچ secret خوانده/چاپ، پرداخت، PAPER یا معامله‌ای انجام نشد.
- نتیجه: مرحله بازیابی و همسان‌سازی اسناد در شاخه کاری انجام شد؛ بازخوانی نهایی و PR در گام بعدی.


### ACT-20261222-OWNER-AUTHORIZED-ASSISTANT-PULLFROG — ثبت PR و CI
- PR ایجاد شد: #115 — https://github.com/David212law/Price_bot/pull/115
- وضعیت اولیه PR: open، ready-for-review، merged=false؛ base=main؛ head=5d786d87b25725ca70e6f58ad3e6039c97c5b47f.
- پاسخ GitHub در زمان ایجاد، mergeable=false گزارش کرد؛ ادغام انجام نشده است.
- CI run اولیه برای head: 50929605264، وضعیت queued؛ نتیجه هنوز مشخص نیست و باید برای head نهایی دوباره بررسی شود.
- این ثبت ledger یک commit جدید ایجاد می‌کند؛ بنابراین CI قبلی مربوط به head پیشین است و به‌تنهایی پذیرش head نهایی را ثابت نمی‌کند.


## ACT-20261222-CI-FAILURE-DOC-GATE-FIX — پیش از اقدام
- زمان: 2026-12-22 UTC؛ شاخه کاری `ops/owner-authorized-assistant-pullfrog-20261222`.
- محرک: CI PR #115 run 50929643815 شکست خورد. شواهد job نشان داد خطا در `test_repository_reference_documents_fit_source_read_budget` است: STATE فاقد برچسب‌های تاریخی مورد انتظار گیت (`آخرین به‌روزرسانی`، `اعتبار:`) و markerهای الزام‌آور سازگاری است؛ علاوه بر آن، CURRENT_TASK عنوان‌های الزامی قدیمی را حفظ نکرده و PLAN/A4 هنوز انقضا را بدون استثنای بازیابی بیان می‌کند.
- مجوز: در محدوده مجوز مستمر مالک برای تکمیل دستیار و اصلاح اسناد ضدفراموشی.
- محدوده: اصلاح docs/STATE.md، docs/CURRENT_TASK.md و docs/PLAN.md روی همان شاخه؛ حفظ رفتار fail-closed برای عملیات عادی و سازگارکردن متن با parser/testهای واقعی؛ سپس read-back و CI.
- ریسک/کنترل: هیچ کد اجرایی، secret، workflow config، permission، account، billing، provider API، PAPER یا trade تغییر نمی‌کند. هیچ merge به main انجام نمی‌شود.
- اقدام پسینی مورد انتظار: STATE حداکثر 50 خط و شامل markerهای اجباری parser؛ CURRENT_TASK شامل دقیقاً یک `## کار جاری` و یک `## اقدام بعدی`؛ PLAN/A4 صریحاً استثنای بازیابی مستند را منعکس کند.


### ACT-20261222-CI-FAILURE-DOC-GATE-FIX — نتیجه پس از اقدام
- اصلاحات docs/STATE.md، docs/CURRENT_TASK.md و docs/PLAN.md ثبت شد.
- STATE اکنون 43 خط است و markerهای parser موجود در scripts/project_control.py را حفظ می‌کند: آخرین به‌روزرسانی، اعتبار، مرجع نهایی، ممنوعیت معامله واقعی، فقط سبد رژیم جاری، و فهرست پنج سند اجباری.
- CURRENT_TASK دقیقاً عنوان‌های الزامی `## کار جاری` و `## اقدام بعدی` را دارد.
- PLAN/A4 اکنون انقضای STATE را از اسناد مفقود/ناخوانا/متناقض جدا می‌کند و مسیر بازیابی A5 را به‌عنوان استثنای مستندسازی با مجوز مالک تصریح می‌کند؛ عملیات اجرایی تا پایان بازیابی همچنان ممنوع است.
- Read-back هر پنج سند از شاخه انجام شد؛ SHAها:
  - PROJECT_CONTROL.md: 884176985f3cf0799a4b87072f4089c2c8f35fe1
  - PROJECT_PLAN.md: de67f2fb67d5aca6b3707c7c3266fe552a3ae1f6
  - docs/STATE.md: e6f3e64a227ba063d0b4abc7db6283b6f9d435ab
  - docs/PLAN.md: 9f0fc3c798f1840250b65e91767b6b616d02984d
  - docs/CURRENT_TASK.md: 5341e705c2507d90b89acc29c1338e23f0a531a9
- CI شکست قبلی: run 50929643815، job unit-tests؛ تنها خطای دیده‌شده در لاگ، test_repository_reference_documents_fit_source_read_budget به علت فقدان تاریخ/markerهای STATE بود. Compile مراحل قبلی موفق بود.
- وضعیت: منتظر CI جدید روی head اصلاح‌شده؛ هنوز هیچ merge، provider call، workflow اجرایی، OAuth، پرداخت یا PAPER انجام نشده است.


## ACT-20261222-UPDATE-HISTORICAL-CI-FIXTURE — پیش از اقدام
- محرک: CI run 50930150278 پس از اصلاح markerها خطای جدیدی نشان داد: `test_repository_reference_documents_fit_source_read_budget`، خط 235، تاریخ آزمون را به‌صورت ثابت 2026-12-20 تعیین کرده، درحالی‌که STATE معتبر جدید 2026-12-22 است؛ در نتیجه تست fixture معتبر را به‌اشتباه «آینده» تلقی می‌کند.
- مجوز: محدوده مستمر مالک برای رفع خطاهای CI و تکمیل دستیار.
- محدوده: فقط به‌روزرسانی تاریخ مرجع در همین تست به تاریخ جاری سند (2026-12-22)؛ هیچ منطق اجرایی یا سند اصلی دیگری تغییر نمی‌کند.
- کنترل: آزمون صرفاً read-only؛ بدون provider call، workflow dispatch، secrets، OAuth، پرداخت یا PAPER/trade؛ PR #115 باقی می‌ماند و merge نمی‌شود.


### ACT-20261222-UPDATE-HISTORICAL-CI-FIXTURE — نتیجه پس از اقدام
- `tests/test_project_control.py` در شاخه کاری به‌روزرسانی شد: تست یکپارچگی مرجع اکنون `today=date(2026, 12, 22)` را به‌کار می‌برد تا با تاریخ معتبر STATE هماهنگ باشد.
- Read-back تأیید کرد تاریخ قدیمی 2026-12-20 در همان فراخوانی باقی نمانده است.
- Commit تغییر تست: 00b64fcec8cc02c148ff714171bbfc5e724cda88.
- هیچ کد عملیاتی/Provider، secret، workflow trigger، permission، حساب یا منطق PAPER تغییر نکرد.
- منتظر CI جدید برای head این شاخه؛ ادغام انجام نشده است.


## ACT-20261222-CI-RETRIGGER-FIXTURE-COMMENT — پیش از اقدام
- هدف: ایجاد یک commit مستند و مرتبط در مسیر `tests/test_project_control.py` تا CI مربوط به PR #115 دوباره روی fixture اصلاح‌شده اجرا شود؛ اجرای قبلی #451 مربوط به snapshot پیش از اصلاح fixture بود.
- محدوده: افزودن توضیح inline کنار تاریخ تست؛ بدون تغییر رفتار تست.
- مجوز: اختیار مستمر مالک برای اصلاح CI و تکمیل پروژه.
- کنترل: فقط CI غیرعملیاتی؛ بدون provider call، workflow اجرایی، secret، OAuth، هزینه، PAPER یا معامله؛ بدون merge.


### ACT-20261222-CI-RETRIGGER-FIXTURE-COMMENT — نتیجه پس از اقدام
- خط تست با توضیح «Keep the fixture date aligned with docs/STATE.md» ثبت شد؛ مقدار تست همان 2026-12-22 باقی ماند.
- Commit: fc448185193bc1752adf5d6ae062813957d8a2aa.
- این تغییر فقط توضیح fixture است؛ هیچ رفتار اجرایی تغییر نکرد.
- منتظر بررسی اینکه GitHub روی head جدید run تازه‌ای ایجاد کند؛ هنوز ادغام نشده است.


## ACT-20261222-PULLFROG-MANUAL-WORKFLOW — پیش از اقدام
- هدف: آماده‌سازی Pullfrog به‌صورت PR-محور با Workflow دستی و فقط‌خواندنی، تا پس از نصب GitHub App توسط مالک قابل آزمون باشد.
- مجوز: دستور صریح مالک برای تکمیل دستیار و Pullfrog، ایجاد شاخه/PR و اصلاح اسناد بدون درخواست تأیید تکراری.
- محدوده: فقط افزودن `.github/workflows/pullfrog.yml` با `workflow_dispatch` و confirmation guard، و مستند `docs/PULLFROG_SETUP.md`؛ به‌روزرسانی STATE/PLAN/CURRENT_TASK برای ثبت وضعیت.
- محدودیت: هیچ event trigger خودکار، schedule، auto-merge، push permission، shell، secret mapping، provider call، OAuth، پرداخت یا PAPER مجاز در این اقدام نیست. Workflow فقط پس از نصب App و پیکربندی امن در Console قابل اجراست.
- ریسک/کنترل: Pullfrog App و OIDC باید توسط مالک در GitHub نصب/تأیید شود؛ shell و code pushes در تنظیمات Pullfrog باید disabled شوند؛ auto-merge و approval خاموش بمانند. مدل/کلید تا تعیین مسیر رایگان و بدون billing تنظیم نمی‌شود.
- پیش‌نیاز: پنج سند مرجع از شاخه کاری همین PR خوانده و بررسی شده‌اند؛ STATE معتبر تا 2026-12-29 است.


### ACT-20261222-PULLFROG-MANUAL-WORKFLOW — نتیجه پس از اقدام
- `.github/workflows/pullfrog.yml` و `docs/PULLFROG_SETUP.md` ایجاد شدند؛ commits: df3dd95940c30a88a9360abda7f1a27d715ef268 و 06d319a2d34310480e3b79d0691fc7c9bfd73259.
- Workflow فقط `workflow_dispatch` دارد؛ confirmation دقیق `RUN_READ_ONLY_TEST`، `contents: read`، `id-token: write`، checkout با `persist-credentials: false`؛ بدون schedule، PR/issue trigger، secret/provider env، push permission یا shell.
- راهنمای نصب، رایگان‌بودن پلن شخصی/عمومی در مقابل جدا بودن هزینه مدل، BYOK، و تنظیمات امنیتی `push=disabled`، `shell=disabled`، `auto-merge=false)، approval خاموش را ثبت می‌کند.
- STATE/CURRENT_TASK/PLAN به‌روزرسانی شدند؛ STATE=43 خط و markerهای parser حفظ شده‌اند. Read-back پنج سند مرجع و فایل‌های جدید انجام شد.
- وضعیت نصب: Pullfrog GitHub App و OAuth انجام نشده؛ این تنها گام وابسته به مالک است. تا نصب App و تنظیم مدل رایگان، هیچ اجرای Pullfrog انجام نمی‌شود.
- هیچ secret خوانده/چاپ یا به workflow پاس داده نشد؛ هیچ provider call، workflow dispatch، پرداخت، PAPER یا معامله‌ای انجام نشد.


## ACT-20261222-PLAN-BUDGET-CI-FIX — پیش از اقدام
- محرک: CI run #459 (50930568574) اکنون از گیت STATE و تست تاریخ عبور کرده، اما در `test_live_core_documents_fit_and_are_fully_injected` شکست خورد؛ `docs/PLAN.md` برابر 6722 کاراکتر است و سقف تست 4500 کاراکتر.
- مجوز: محدوده مستمر مالک برای اصلاح اسناد ضدفراموشی و تکمیل مدیر.
- محدوده: بازنویسی فشرده docs/PLAN.md زیر 4500 کاراکتر با حفظ تمام گیت‌های ضدفراموشی، PAPER ONLY، T1-T8 و برنامه Pullfrog/Groq/Qwen.
- کنترل: هیچ کد اجرایی، workflow، secret، provider، permission، OAuth، billing، PAPER یا trade تغییر نمی‌کند؛ پس از read-back، CI باید دوباره ارزیابی شود.


### ACT-20261222-PLAN-BUDGET-CI-FIX — نتیجه پس از اقدام
- docs/PLAN.md فشرده‌سازی شد؛ حجم نهایی 3886 کاراکتر (زیر سقف 4500).
- بخش‌های الزامی A2، fail-closed، PAPER ONLY، T1-T8، A5 بازیابی STATE، دستیار Groq/Qwen و Pullfrog حفظ شدند.
- Read-back تأیید کرد STATE=43 خط و CURRENT_TASK headingهای الزامی را حفظ می‌کند.
- Commit: c50713f69bf2d982c75975620ad4202cfec8d39f.
- CI قبلی #459 به علت همین محدودیت 4500 کاراکتری شکست خورد؛ منتظر run تازه روی این نسخه فشرده هستیم.
- هیچ کد اجرایی، provider، secret، permission، OAuth، billing، PAPER یا معامله‌ای تغییر نکرد.


## ACT-20261222-PULLFROG-WORKFLOW-INVENTORY-CI-FIX — پیش از اقدام
- محرک: CI run #462 (50930734281) پس از عبور از گیت اسناد و بودجه، در `test_checked_out_active_workflow_files_match_allowlist` شکست خورد؛ فایل جدید `pullfrog.yml` در فهرست مجاز health monitor و inventory docs ثبت نشده بود.
- مجوز: محدوده مستمر مالک برای تکمیل Pullfrog و رفع CI.
- محدوده: افزودن pullfrog.yml به EXPECTED_WORKFLOWS، به‌روزرسانی آزمون inventory، README و docs/WORKFLOW_CATALOG.md تا دو workflow ریشه‌ای دقیقاً مستند شوند.
- کنترل: Pullfrog همچنان فقط دستی/confirmation-guarded؛ بدون schedule/event trigger، provider key، shell/push/auto-merge. هیچ OAuth، dispatch، provider call، billing، PAPER یا معامله انجام نمی‌شود.


### ACT-20261222-PULLFROG-WORKFLOW-INVENTORY-CI-FIX — نتیجه پس از اقدام
- `scripts/health_monitor.py`: EXPECTED_WORKFLOWS اکنون شامل control_center_tests.yml و pullfrog.yml است.
- `tests/test_health_monitor.py`: آزمون inventory به دو workflow ریشه‌ای مجاز به‌روزرسانی شد؛ assertions مستندات نیز به «Two top-level workflow files» تغییر کرد.
- README.md و docs/WORKFLOW_CATALOG.md هر دو workflow را با وضعیت درست شرح می‌دهند؛ Pullfrog فقط دستی، confirmation-guarded و غیرفعال تا نصب App/default branch.
- Read-back فایل‌های کد، تست و مستندات انجام شد؛ allowlist/test/docs هم‌راستا هستند.
- CI شکست قبلی #462 به‌علت ثبت‌نشدن pullfrog.yml در inventory بود؛ منتظر CI تازه پس از اصلاح هستیم.
- Commitهای مرتبط: 6b894c5c208768b0c2a50a4b28c7ea2c8c33498f، be89a0e1d8df7e62b0ad61109082afeba80e815a، 6f1b6212e285764c768a7c3a04d02cdf574358fc، 40e23916c4211f190919df46ac47700726dbadd4.
- Workflow هنوز اجرا نشده؛ OAuth/App، provider key، پرداخت، PAPER و معامله انجام نشده‌اند.


## ACT-20261222-PULLFROG-SHELL-NUANCE-DOC — پیش از اقدام
- هدف: تکمیل راهنمای Pullfrog با محدودیت مهم مستندات رسمی: shell=disabled ابزار shell عامل را حذف می‌کند، اما اجرای setup/dependency scripts و git/repository code را به‌طور مطلق تضمیناً متوقف نمی‌کند.
- مجوز: محدوده مستمر مالک برای تکمیل مستندات و Pullfrog.
- محدوده: فقط docs/PULLFROG_SETUP.md؛ افزودن هشدار درباره اجرای کد repo، hooks و model allowance اولیه شخصی؛ بدون تغییر workflow یا تنظیمات.
- کنترل: workflow همچنان بدون shell tool، hook، dependency install یا build؛ هیچ provider/secret/OAuth/billing/dispatch/PAPER/trade.


### ACT-20261222-PULLFROG-SHELL-NUANCE-DOC — نتیجه پس از اقدام
- docs/PULLFROG_SETUP.md اصلاح شد تا صریحاً بگوید shell=disabled ابزار shell عامل را حذف می‌کند، اما setup/dependency scripts و git/repository code ممکن است همچنان در sandbox اجرا شوند.
- راهنما اکنون هشدار می‌دهد در آزمون اولیه hook، dependency install، build یا script سفارشی اضافه نشود.
- allowance مقدماتی شخصی Pullfrog به‌عنوان موقت/یک‌باره و جدا از سهمیه دائمی ذکر شد.
- Read-back تأیید شد؛ commit: c22cd6f9a6fe47422456bc81561b162409d6c799.
- هیچ workflow، provider key، secret، OAuth، billing یا اجرای عامل انجام نشد.


## ACT-20261222-STATUS-REFRESH-AFTER-CI-AUDIT — پیش از اقدام
- هدف: همگام‌سازی STATE و CURRENT_TASK با شواهد جدید PR #115، CI #466، ممیزی Groq PR #114، وضعیت Qwen و آماده‌سازی Pullfrog.
- مجوز: اختیار مستمر مالک برای تکمیل دستیار/Pullfrog و ثبت دائمی وضعیت.
- محدوده: فقط docs/STATE.md و docs/CURRENT_TASK.md؛ بدون تغییر workflow یا کد اجرایی.
- شواهد: CI run #466 (50930941487) موفق؛ PR #115 باز، mergeable=true و هنوز ادغام نشده. PR #114 دارای schedule روزانه، permissions نوشتن PR/Issue و prompt مستقیم از متن untrusted؛ یک run Groq موفق بوده ولی تست واحد/کنترل quota کامل ندارد. PR #108 فقط workflow_dispatch و تا وقتی workflow در default branch نباشد قابل اجرا نیست. آزمایش جداگانه Qwen روی fixture به علت پذیرش NaN شکست خورده است.
- کنترل: هیچ merge، dispatch، provider call، OAuth، secret access، پرداخت، PAPER یا معامله انجام نمی‌شود.


### ACT-20261222-STATUS-REFRESH-AFTER-CI-AUDIT — نتیجه پس از اقدام
- STATE و CURRENT_TASK با شواهد تازه همگام شدند؛ STATE=43 خط و markerهای گیت حفظ شده‌اند؛ CURRENT_TASK=2287 کاراکتر و headingهای الزامی موجودند.
- PR #115: open، mergeable=true، unmerged؛ CI #466 (50930941487) موفق روی snapshot آزموده‌شده.
- Groq PR #114: یک run موفق مشاهده شد، اما workflow دارای schedule روزانه، write permissions و prompt-injection exposure است؛ quota preflight و تست واحد کافی وجود ندارد.
- Qwen: PR #108 workflow_dispatch-only است و روی default branch اجرا نشده؛ آزمایش fixture جداگانه با NaN fail شد؛ Qwen تأیید نشده.
- Pullfrog: Workflow دستی و راهنما آماده در PR #115؛ OAuth/App و انتخاب مدل رایگان هنوز انجام نشده است.
- هیچ merge، dispatch، provider call، OAuth، secret access، خرید، billing، PAPER یا معامله انجام نشد.


## ACT-20261222-MERGE-PR115-OWNER-AUTHORIZED — پیش از اقدام
- هدف: ادغام PR #115 به main برای انتشار مسیر بازیابی ضدفراموشی، اصلاحات CI/inventory و Workflow دستی Pullfrog.
- مجوز: دستور صریح و جاری مالک در این گفتگو برای تکمیل دستیار و Pullfrog بدون توقف برای درخواست مجوزهای تکراری؛ این اقدام فقط به PR #115 محدود است.
- شواهد: PR #115 open و mergeable=true؛ Control Center Tests run #472 (50931188587) success روی commit شامل تمام تغییرات اجرایی/تستی؛ commitهای پس از آن فقط ledger بوده‌اند. STATE=43 خط، PLAN=3886 کاراکتر.
- محدوده: squash merge فقط PR #115 با expected head فعلی؛ هیچ merge برای PR #114 یا #108 انجام نمی‌شود.
- ریسک/کنترل: Pullfrog workflow دستی و confirmation-guarded باقی می‌ماند؛ GitHub App/OAuth نصب نیست، پس عامل فعال نمی‌شود. بدون provider call، secret access، dispatch، billing، PAPER یا معامله.


## ACT-20261222-POST-MERGE-STATE-REFRESH — پیش از اقدام
- محرک: PR #115 با squash commit `7ac9f833225366e7fbd82197f9bd0c3e6d74e9d3` در main ادغام شد؛ docs/STATE و docs/CURRENT_TASK هنوز آن را باز/ادغام‌نشده نشان می‌دهند.
- مجوز: دستور صریح مالک برای تکمیل دستیار/Pullfrog بدون درخواست مجوز تکراری، شامل ادغام PR #115 پس از CI موفق.
- محدوده: شاخه مستقل `ops/post-merge-state-refresh-20261222`؛ به‌روزرسانی فقط PROJECT_CONTROL metadata، docs/STATE.md، docs/CURRENT_TASK.md و دفتر اقدامات برای ثبت نتیجه ادغام و گام owner-only Pullfrog.
- شواهد: PR #115 merged=true؛ CI #472 (50931188587) success؛ STATE 43 خط و PLAN 3886 کاراکتر در PR پیش از merge.
- محدودیت: Pullfrog GitHub App/OAuth هنوز نصب نشده؛ workflow دستی در main موجود است اما غیرعملیاتی تا نصب App و پیکربندی free-only. PR #114 و #108 ادغام نمی‌شوند.
- کنترل: هیچ provider call، dispatch، secret access، billing، PAPER یا معامله انجام نمی‌شود.


### ACT-20261222-MERGE-PR115-OWNER-AUTHORIZED — نتیجه پس از اقدام
- PR #115 با موفقیت squash-merge شد؛ merge commit: 7ac9f833225366e7fbd82197f9bd0c3e6d74e9d3.
- اکنون در main موجود است: پروتکل بازیابی اسناد، اولویت تکمیل دستیار/Pullfrog، Workflow دستی Pullfrog، راهنمای docs/PULLFROG_SETUP.md، inventory به‌روزشده و تست‌های CI.
- CI #472 (50931188587) success بود؛ هیچ PR #114 یا #108 ادغام نشد.
- Pullfrog هنوز نصب/متصل نیست؛ workflow فقط دستی است و تا نصب App/OAuth و پیکربندی مدل رایگان توسط مالک اجراشدنی/عملیاتی نیست.
- docs/STATE.md و docs/CURRENT_TASK.md روی شاخه پس از ادغام به‌روزرسانی شدند؛ STATE=44 خط؛ docs/PLAN.md=3886 کاراکتر؛ پنج سند read-back شدند.
- SHAهای read-back:
  - PROJECT_CONTROL.md: 8aedb1c8a5d9782d8305f87a591f95ffb2383fce
  - PROJECT_PLAN.md: a005b4eddb175744e64428c6583c56b274603e0b
  - docs/STATE.md: 664402563eed7c2b0b4a1bc3691a5da2aca856f4
  - docs/PLAN.md: 7285983a4a1b8e284c9826a87adf1c8f53b9090b
  - docs/CURRENT_TASK.md: a53f0d175d19a84d763f69e3acb9d9890208e226
- هیچ provider call، OAuth/App install، secret access، billing، PAPER یا معامله‌ای انجام نشد.


## ACT-20261222-POST-MERGE-DOCS-CI-TRIGGER — پیش از اقدام
- هدف: trigger کردن Control Center Tests برای PR #116 پس از به‌روزرسانی STATE/CURRENT_TASK روی main.
- مجوز: اختیار مستمر مالک برای تکمیل و ثبت وضعیت.
- محدوده: افزودن یک توضیح تستی در tests/test_project_control.py که قرارداد تاریخ/markerهای STATE را مستند کند؛ بدون تغییر رفتار تست.
- کنترل: فقط CI غیرعملیاتی؛ بدون provider call، dispatch، secret، OAuth، billing، PAPER یا trade.


### ACT-20261222-POST-MERGE-DOCS-CI-TRIGGER — نتیجه پس از اقدام
- تست `test_repository_reference_documents_fit_source_read_budget` اکنون توضیح می‌دهد که تاریخ fixture و markerهای STATE باید با STATE مورخ 2026-12-22 هم‌راستا باشند.
- رفتار آزمون تغییر نکرد؛ فقط توضیح inline به‌روزرسانی شد.
- Commit: 11e8061fbf717e5da5fa1605f44d867cdf18f3a4.
- منتظر CI تازه برای PR #116 هستیم.


## ACT-20261222-MERGE-PR116-OWNER-AUTHORIZED — پیش از اقدام
- هدف: ادغام PR #116 برای همگام‌سازی دائمی STATE/CURRENT_TASK و metadata پس از ادغام PR #115.
- مجوز: دستور مستمر و صریح مالک برای تکمیل دستیار/Pullfrog بدون درخواست مجوز تکراری؛ این PR صرفاً اسناد وضعیت و ledger است.
- شواهد: PR #116 باز و mergeable؛ CI Control Center Tests run #478 (50931688154) success؛ STATE=44 خط، PLAN=3886 کاراکتر، CURRENT_TASK=2151 کاراکتر؛ پنج سند read-back شده‌اند.
- محدوده: فقط PR #116 به main؛ هیچ کد اجرایی یا workflow جدیدی در این PR نیست.
- کنترل: PR #114/#108 ادغام نمی‌شوند؛ بدون provider call، dispatch، secret، OAuth، billing، PAPER یا trade.


## ACT-20261222-PULLFROG-GROQ-FREE-READONLY — پیش از اقدام
- هدف: اتصال امن Groq به Workflow دستی Pullfrog با مدل رایگان فعلی Groq و استفاده از GitHub Actions secret موجود با نام GROQ_API_KEY.
- مجوز: تصمیم صریح و مستمر مالک در PROJECT_CONTROL.md بخش 0 برای تکمیل Pullfrog، اصلاح workflow/اسناد، شاخه و PR و آزمون read-only بدون هزینه؛ بدون درخواست تأیید تکراری.
- مبنا: پنج سند الزامی از main در همین نشست بازخوانی شدند؛ STATE/CURRENT_TASK معتبر تا 2026-12-29. Workflow فعلی فقط workflow_dispatch و confirmation دقیق RUN_READ_ONLY_TEST دارد.
- محدوده: شاخه feat/pullfrog-groq-free-readonly-20261222؛ تغییر فقط workflow Pullfrog و مستندات setup/status/ledger. انتخاب مدل `groq/openai/gpt-oss-120b` بر اساس فهرست مدل Groq و نمونه syntax رسمی Pullfrog؛ secret فقط با نام متغیر به env نگاشت می‌شود و مقدار آن خوانده/چاپ/تغییر نمی‌شود.
- کنترل: BYOK؛ بدون Router، پرداخت، خرید، کارت، اشتراک، OAuth، dispatch یا provider call. push/shell/approval/auto-merge و تمام automationها خاموش می‌مانند. فقط آزمون دستی read-only پس از نصب App و تأیید رایگان‌بودن/سهمیه مجاز است. هیچ merge به main انجام نمی‌شود.


### ACT-20261222-PULLFROG-GROQ-FREE-READONLY — نتیجه پس از اقدام
- شاخه مستقل از main ساخته شد: `feat/pullfrog-groq-free-readonly-20261222`.
- Workflow اصلاح شد: مدل `groq/openai/gpt-oss-120b`، env mapping برای `GROQ_API_KEY`، حفظ trigger دستی و confirmation دقیق، و دستور توقف در 429/quota/billing/missing credential/هزینه نامعلوم بدون retry یا fallback.
- docs/PULLFROG_SETUP.md، docs/STATE.md و docs/CURRENT_TASK.md به‌روزرسانی شدند؛ STATE=44 خط باقی ماند.
- Commitهای تغییر: workflow `0e04085a5b2fe914ea64715553cc9b339d33ac7a`؛ setup `2752dd675d870c7f8947c600aedec8e2ebf63f46`؛ STATE `8041595655a6aed51ca3e1e5b8f3da88be08afea`؛ CURRENT_TASK `9a6f85871c0c3ad79641e8c7e311bd89019082e4`.
- Secret فقط به نام متغیر ارجاع داده شد؛ مقدار آن خوانده/چاپ/تغییر نشد. هیچ provider call، workflow dispatch، OAuth، billing، PAPER یا معامله‌ای انجام نشد.
- گام بعد: بازخوانی/fingerprint پنج سند و diff؛ سپس PR Draft و انتظار CI. هیچ merge به main انجام نمی‌شود.

- پس‌بررسی: اولین جایگزینی متنی STATE به‌دلیل تفاوت عبارت، محتوای مورد انتظار را وارد نکرد؛ read-back این نقص را آشکار کرد. اصلاح شد و STATE دوباره خوانده شد (47 خط). CURRENT_TASK نیز پس از read-back اصلاح شد تا بازبینی PR مقدم بر نصب App باشد. هیچ تغییری به main نرسید.

### ACT-20261222-PULLFROG-GROQ-FREE-READONLY — ثبت PR
- PR #117 ایجاد شد: https://github.com/David212law/Price_bot/pull/117؛ شاخه `feat/pullfrog-groq-free-readonly-20261222` به `main`، Draft، باز و ادغام‌نشده.
- هنگام ایجاد، GitHub مقدار mergeable را false برگرداند؛ CI و علت وضعیت mergeability هنوز بررسی نشده و نباید PASS فرض شود.
- هیچ dispatch، provider call، نصب App/OAuth، secret access، billing، PAPER یا معامله انجام نشد. Merge ممنوع تا بازبینی و مجوز جداگانه مالک.


## ACT-20261222-PULLFROG-GROQ-HARDENING — ادامه بازبینی
- مبنا: پنج سند الزامی از main در همین turn مجدداً خوانده شدند؛ fingerprint: PROJECT_CONTROL.md=8aedb1c8a5d9782d8305f87a591f95ffb2383fce؛ PROJECT_PLAN.md=a005b4eddb175744e64428c6583c56b274603e0b؛ STATE.md=664402563eed7c2b0b4a1bc3691a5da2aca856f4؛ PLAN.md=7285983a4a1b8e284c9826a87adf1c8f53b9090b؛ CURRENT_TASK.md=a53f0d175d19a84d763f69e3acb9d9890208e226.
- هدف: سخت‌سازی PR #117 و تصحیح توضیحات هزینه/مدل پس از بررسی مستندات رسمی Pullfrog و Groq.
- یافته: action.yml ورودی‌های رسمی `model`، `push` و `shell` را می‌پذیرد؛ مستندات Pullfrog برای Groq، `GROQ_API_KEY` در GitHub Actions Secrets و model specifier را نمونه زده‌اند. Groq Free Plan برای مدل فعلی محدودیت پایه دارد؛ سهمیه حساب‌محور باید در Limits بررسی شود. Pullfrog for OSS فقط برای پروژه‌های پذیرفته‌شده است؛ عضویت این ریپو فرض نمی‌شود.
- محدوده: همان شاخه PR #117؛ فقط read-only hardening و مستندات؛ بدون merge, dispatch, provider call, OAuth, secret read, billing یا PAPER.

### ACT-20261222-PULLFROG-GROQ-HARDENING — نتیجه پس از اقدام
- Workflow به‌روزرسانی شد: علاوه بر مدل Groq و env mapping امن، ورودی‌های رسمی `push: disabled` و `shell: disabled` صریحاً اضافه شدند. اعتبار ورودی‌ها با `action.yml` رسمی Pullfrog بررسی شد.
- docs/PULLFROG_SETUP.md اصلاح شد: سهمیه پایه فعلی Groq Free برای مدل موردنظر و الزام بررسی Limits، تفاوت رایگان‌بودن پلن Pullfrog با هزینه مدل، عدم فرض عضویت Pullfrog for OSS، و محدودیت prompt در تضمین retry توضیح داده شد.
- docs/STATE.md به 47 خط محدود ماند؛ CURRENT_TASK با PR #117 و تنظیمات سخت‌شده همسو شد. PR #117 همچنان Draft/open و mergeable است.
- CI run #486 (51037653490) برای head قبلی در زمان ثبت این یادداشت in_progress بود؛ نتیجه نهایی باید روی آخرین head دوباره بررسی شود.
- هیچ provider call، dispatch، OAuth، secret read، billing، PAPER یا trade انجام نشد. main دست‌نخورده ماند؛ merge به main طبق PROJECT_CONTROL بخش 0 بدون مجوز جداگانه و صریح انجام نمی‌شود.


## ACT-20261222-PULLFROG-PR117-READONLY-AUDIT — پیش از اقدام
- هدف: بازبینی نهایی PR #117، تأیید وضعیت CI روی آخرین head، بررسی امنیت workflow و تعیین موانع نصب/اجرای Pullfrog.
- مجوز: درخواست صریح مالک «همه رو انجام بده» در محدوده بررسی، آماده‌سازی و آزمون read-only Pullfrog؛ محدودیت PROJECT_CONTROL بخش 0 پابرجاست: merge به main فقط با مجوز جداگانه و صریح، OAuth/App فقط توسط مالک.
- مبنا: پنج سند مرجع از main در همین نشست خوانده شدند؛ PROJECT_CONTROL=8aedb1c8a5d9782d8305f87a591f95ffb2383fce؛ PROJECT_PLAN=a005b4eddb175744e64428c6583c56b274603e0b؛ STATE=664402563eed7c2b0b4a1bc3691a5da2aca856f4؛ PLAN=7285983a4a1b8e284c9826a87adf1c8f53b9090b؛ CURRENT_TASK=a53f0d175d19a84d763f69e3acb9d9890208e226.
- محدوده: فقط GET/read-only بررسی PR #117، diff، review threads، CI runها، workflow و مستندات رسمی Pullfrog؛ ثبت نتیجه در همین ledger روی شاخه PR.
- کنترل: بدون merge، dispatch، provider call، OAuth/App install، secret read/change، billing، خرید، PAPER یا trade. CI فقط به‌عنوان تست کد/واحد تفسیر می‌شود، نه آزمون عملیاتی Pullfrog.

### ACT-20261222-PULLFROG-PR117-READONLY-AUDIT — نتیجه پس از اقدام
- PR #117 در زمان بازبینی open، Draft، unmerged و mergeable=true بود؛ head=2fdeed4574575e933ed020b8e0bef7960ebced47؛ base main=e0be7a19ab2bbd59c3cd1aae5679da6c346e690c.
- Diff نهایی 5 فایل را تغییر می‌دهد: .github/workflows/pullfrog.yml، docs/PULLFROG_SETUP.md، docs/STATE.md، docs/CURRENT_TASK.md و همین ledger. هیچ کد موتور معاملاتی، secret value، permission مخزن یا تنظیم حسابی تغییر نکرده است.
- Workflow فقط workflow_dispatch دارد و confirmation دقیق RUN_READ_ONLY_TEST را می‌خواهد؛ مجوز محتوا read-only است؛ مدل Groq pin شده؛ push: disabled و shell: disabled اعمال شده؛ GROQ_API_KEY فقط به env همان step map می‌شود. مقدار secret مشاهده/چاپ/تغییر نشده است.
- بررسی PR: هیچ review submission، inline review thread یا PR comment وجود ندارد.
- CI روی آخرین head: Control Center Tests run 51037741425 موفق؛ job unit-tests و تمام مراحل موفق. این CI تست خود Pullfrog/مدل Groq نیست. Artifact مربوط به آن نیز وجود ندارد.
- CI قبلی run 51037653490 نیز success است اما روی head قبلی اجرا شده بود؛ معیار نهایی head، run 51037741425 است.
- مانع اجرای workflow: GitHub مستند می‌کند workflow_dispatch فقط وقتی قابل اجراست که فایل workflow در default branch وجود داشته باشد. PR #117 هنوز merge نشده، بنابراین نسخه به‌روزشده workflow از PR را نمی‌توان با Run workflow آزمود. هیچ دورزدنی یا trigger خودکار اضافه نشد.
- ممیزی رسمی Pullfrog: GitHub App و workflow هر دو لازم‌اند؛ نصب App به‌تنهایی اجرا را فعال نمی‌کند؛ تنظیمات Console باید جداگانه انجام شوند. Shell=disabled ابزار shell عامل را حذف می‌کند اما مانع قطعی اجرای همه setup/dependency scripts یا کد repository نیست؛ در آزمون نخست هیچ hook/build/script اضافی مجاز نیست.
- نتیجه: بازبینی کد و CI برای PR #117 با شواهد PASS؛ آزمون عملیاتی Pullfrog، سهمیه واقعی Groq، نصب GitHub App/OAuth و تنظیمات Console همچنان OPEN و فقط توسط مالک/پس از انتشار مجاز قابل تکمیل‌اند.
- هیچ merge به main، dispatch، provider call، OAuth/App install، secret access، billing، PAPER یا trade انجام نشد. PR #114 و #108 دست‌نخورده ماندند.
- اقدام بعدی: مالک باید پس از بررسی و مجوز جداگانه merge، PR #117 را منتشر کند؛ سپس App را فقط برای همین repo نصب و تنظیمات push=disabled، shell=disabled، approval=false، auto-merge=false و تمام automationها=off را در Console اعمال کند؛ سهمیه Free را در Groq Limits تأیید کند؛ بعد فقط آزمون دستی read-only انجام شود.


## ACT-20261222-PULLFROG-PR117-SQUASH-MERGE — پیش از اقدام
- هدف: ادغام کنترل‌شده PR #117 به main با روش Squash پس از مجوز صریح مالک.
- مجوز: مالک در گفتگو صریحاً گفت «بله موافقم» در پاسخ به درخواست مشخص Squash Merge PR #117.
- مبنا: پنج سند الزامی از main در همین نوبت بازخوانی شدند؛ snapshot اصلی main=e0be7a19ab2bbd59c3cd1aae5679da6c346e690c. PR #117 باز، Draft، unmerged و mergeable=true؛ head=caa3ede8baffc75365586dd9cbe1c322fbf87f21.
- بازبینی: پنج فایل تغییرکرده؛ workflow فقط workflow_dispatch و confirmation دقیق RUN_READ_ONLY_TEST؛ contents:read؛ مدل Groq pin؛ push و shell disabled؛ secret فقط به env step map شده و مقدارش خوانده/چاپ/تغییر نشده؛ review/comments/threads خالی.
- CI: run 51041568253 روی همین head موفق، job unit-tests موفق. این فقط CI کد است و آزمون عملیاتی Pullfrog/Groq نیست.
- محدودیت بررسی: endpoint خواندن branch protection با 403 رد شد؛ rulesets قابل مشاهده خالی بود. Merge API باید تمام قواعد GitHub را خودش enforce کند؛ هیچ check یا قاعده‌ای دور زده نمی‌شود. اگر GitHub merge را رد کند، توقف و گزارش.
- اعلام مالک: GitHub App قبلاً نصب شده است؛ این اعلام به‌عنوان گزارش مالک ثبت می‌شود، نه تأیید مستقل نصب یا تنظیمات Console.
- محدوده: فقط PR #117 به main با squash؛ PRهای #114 و #108 دست‌نخورده. بدون dispatch، provider call، secret access، billing، خرید، PAPER یا معامله.
- نتیجه پس از اقدام باید با SHA ادغام، وضعیت PR، main و CI پس از merge ثبت شود.


## ACT-20261222-PULLFROG-PR117-POSTMERGE-DOCSYNC — پیش از اقدام
- هدف: ثبت نتیجه Squash Merge PR #117 و همسان‌سازی STATE/CURRENT_TASK با وضعیت جدید Pullfrog.
- مجوز: اختیار مستمر مالک برای به‌روزرسانی اسناد و ایجاد شاخه/PR در برنامه تکمیل Pullfrog؛ این اقدام فقط مستندسازی است و PR جدید بدون مجوز جداگانه ادغام نخواهد شد.
- مبنا: پنج سند الزامی از main پس از merge دوباره خوانده شدند؛ merge commit=139c42cdf05346c0d26c290024a6581962000df6.
- شواهد: PR #117 merged=true؛ CI run 51042276643 روی head نهایی PR success. Pullfrog bot در PR #117 کامنت آغاز فعالیت و لینک workflow-run گذاشت؛ این شاهدی از پاسخ‌گویی App به رویداد PR است، نه اثبات تکمیل review یا موفقیت مدل/Groq. صفحه جزئیات workflow-run از این اتصال قابل خواندن نبود؛ review submission و inline thread وجود ندارد.
- اعلام مالک: GitHub App قبلاً نصب شده است. وضعیت Console (approval=false, auto-merge=false, push/shell disabled, automations off) و سهمیه حساب Groq هنوز مستقلاً تأیید نشده‌اند.
- محدوده: فقط docs/STATE.md، docs/CURRENT_TASK.md و همین ledger؛ بدون workflow dispatch، provider call، secret access، billing، PAPER یا trade. PR #114 و #108 بدون تغییر.


### ACT-20261222-PULLFROG-PR117-POSTMERGE-DOCSYNC — نتیجه پس از اقدام
- PR #117 با Squash ادغام شد؛ merge commit `139c42cdf05346c0d26c290024a6581962000df6`; PR وضعیت merged=true و closed دارد.
- CI روی head نهایی PR `5fb2257d8b42d1b57e9d1f16efff5dd3631c7f49` با run `51042276643` موفق شد؛ این آزمون workflow Control Center است، نه اجرای Pullfrog/Groq.
- Pullfrog bot یک پیام آغاز فعالیت و لینک workflow-run روی PR #117 گذاشت. جزئیات اجرای لینک‌شده از این اتصال قابل بازیابی نبود؛ هیچ review submission یا inline review thread ثبت نشده است. پس فقط پاسخ‌گویی bot به رویداد PR مشاهده شده، نه قبولی آزمون read-only یا موفقیت provider.
- docs/STATE.md و docs/CURRENT_TASK.md اصلاح شدند: نصب App به‌عنوان اعلام مالک ثبت شد؛ تنظیمات Console و سهمیه واقعی Groq همچنان تأییدنشده‌اند. STATE=47 خط.
- Read-back: STATE blob `47ffbb8451cdb574ce424ed9f8ddb2f433844493`; CURRENT_TASK blob `0c3855ded2244b9120e30ca97c200fdea1855f52`. نتیجه در همین شاخه ثبت می‌شود و برای main یک PR مستندسازی جداگانه ساخته خواهد شد؛ merge آن انجام نمی‌شود.
- بدون dispatch دستی، provider call مستقل، secret access، billing، خرید، PAPER یا trade. PR #114 و #108 دست‌نخورده.


## ACT-20261222-PULLFROG-PR118-OWNER-AUTHORIZED-MERGE — پیش از اقدام
- هدف: ادغام کنترل‌شده PR #118 برای همسان‌سازی STATE و CURRENT_TASK با وضعیت واقعی پس از ادغام PR #117.
- مجوز: تأیید صریح مالک در گفتگو: «بله» در پاسخ به درخواست مشخص ادغام PR #118 پس از بازبینی نهایی و CI موفق.
- مبنا: پنج سند الزامی از main در همین نوبت بازخوانی شدند؛ PROJECT_CONTROL=8aedb1c8a5d9782d8305f87a591f95ffb2383fce؛ PROJECT_PLAN=a005b4eddb175744e64428c6583c56b274603e0b؛ STATE=ffcad84ee8db297467d9089b60586a3161c3effb؛ PLAN=7285983a4a1b8e284c9826a87adf1c8f53b9090b؛ CURRENT_TASK=00f039421292d2a6124eebb960562a5b077617ba.
- بازبینی: PR #118 فقط docs/STATE.md، docs/CURRENT_TASK.md و action_ledger.md را تغییر می‌دهد؛ 29 additions و 11 deletions؛ هیچ کد اجرایی، workflow، secret، مجوز یا منطق معاملاتی تغییر نمی‌کند. PR باز، Draft، mergeable=true و head اولیه=d5f615b4a735f152f5bc0316ad61fa4a8a20eada.
- CI روی head اولیه: Control Center Tests run 51042595629 با conclusion=success؛ چون ledger این رکورد پیشینی را به شاخه اضافه می‌کند، CI باید روی head نهایی تازه نیز موفق شود.
- محدوده: فقط PR #118 به main با روش squash و expected_head_sha؛ PR #114 و #108 دست‌نخورده. هیچ dispatch، provider call، secret access، billing، خرید، PAPER یا معامله.
- شرط توقف: اگر CI روی head نهایی موفق نباشد، head تغییر کند، mergeable نباشد یا GitHub merge را رد کند، ادغام متوقف و فقط گزارش می‌شود.


### ACT-20261222-PULLFROG-PR118-OWNER-AUTHORIZED-MERGE — نتیجه پس از اقدام
- PR #118 با تأیید صریح مالک پس از بازبینی نهایی و CI موفق، از Draft به Ready for review تبدیل و با روش Squash ادغام شد؛ merge commit=`0e5bda274100e799aac06267504ab9d3abcce5c1`; PR اکنون closed و merged=true است.
- head نهایی پیش از ادغام `7a9977c28a2c49fc56b75dfaabfb1f7afdc5bcdf` بود. CI روی همین head: Control Center Tests run `51047779868` با conclusion=success.
- تغییرات PR فقط docs/STATE.md، docs/CURRENT_TASK.md و همین ledger بود؛ 39 additions و 11 deletions در PR نهایی. هیچ کد اجرایی، workflow، secret، permission، تنظیم حساب یا منطق معاملاتی تغییر نکرد.
- پس از ادغام، پنج سند از main دوباره خوانده شدند. STATE blob=`47ffbb8451cdb574ce424ed9f8ddb2f433844493`؛ CURRENT_TASK blob=`0c3855ded2244b9120e30ca97c200fdea1855f52`. مشخص شد PROJECT_PLAN هنوز وضعیت قدیمی نصب Pullfrog را دارد؛ برای همسان‌سازی آن و ثبت تأییدهای مالک، شاخه مستقل `docs/post-pr118-merge-state-sync-20261222` ساخته شد.
- مالک در گفتگو تأیید کرد تنظیمات Console موردبحث خاموش‌اند و سهمیه رایگان Groq موجود است؛ این‌ها گزارش مالک‌اند و از اتصال GitHub مستقلاً قابل راستی‌آزمایی نیستند. اجرای واقعی Pullfrog، نتیجه review، جزئیات run قبلی و مصرف مدل همچنان اثبات نشده‌اند.
- بدون workflow dispatch، provider call، secret access، billing، خرید، PAPER یا معامله. PR #114 و #108 دست‌نخورده ماندند.


## ACT-20261222-PULLFROG-PR119-OWNER-AUTHORIZED-MERGE — پیش از اقدام
- هدف: تکمیل همسان‌سازی مستندات Pullfrog و ثبت وضعیت تأییدشده توسط مالک، سپس ادغام PR #119 به main.
- مجوز: تأیید صریح مالک در همین گفتگو: «بله» در پاسخ به درخواست مشخص ادغام PR #119 با روش Squash.
- مبنا: پنج سند الزامی از main در همین نوبت خوانده شدند؛ PROJECT_CONTROL=8aedb1c8a5d9782d8305f87a591f95ffb2383fce؛ PROJECT_PLAN=a005b4eddb175744e64428c6583c56b274603e0b؛ STATE=47ffbb8451cdb574ce424ed9f8ddb2f433844493؛ PLAN=7285983a4a1b8e284c9826a87adf1c8f53b9090b؛ CURRENT_TASK=0c3855ded2244b9120e30ca97c200fdea1855f52.
- بازبینی: PR #119 فقط PROJECT_PLAN.md، docs/CURRENT_TASK.md و action_ledger.md را تغییر می‌دهد؛ تغییرات مستندسازی‌اند و هیچ workflow، کد اجرایی، secret، permission، تنظیم حساب یا منطق PAPER/معاملاتی را تغییر نمی‌دهند. PR باز، Draft، mergeable=true؛ head=13ad41956e8e9fc60bab64195778475e74f31b00.
- CI روی head فعلی: Control Center Tests run 51048050767 با conclusion=success؛ job unit-tests و مراحل compile و unit tests همگی موفق.
- محدوده: فقط PR #119 به main با روش Squash و expected_head_sha؛ PR #114 و #108 دست‌نخورده. بدون dispatch، provider call، secret access، billing، خرید، PAPER یا معامله.
- شرط توقف: تغییر head، شکست/نامشخص‌بودن CI، از دست رفتن mergeability یا رد درخواست GitHub؛ در این حالت ادغام انجام نشود و فقط گزارش شود.


## ACT-20261222-PULLFROG-PR119-POSTMERGE-AUDIT — پیش از اقدام
- هدف: ثبت نتیجه ادغام PR #119، ثبت وضعیت ممیزی read-only رویدادهای Pullfrog، و مشخص‌کردن اقدام بعدی بدون اجرای مدل.
- مبنا: PR #119 با Squash ادغام شد؛ merge commit=`debe4124d27d243751396200d6cf4ee0783f084c`. پنج سند از main پس از ادغام خوانده شدند: PROJECT_CONTROL=`8aedb1c8a5d9782d8305f87a591f95ffb2383fce`؛ PROJECT_PLAN=`a733cfc53114cf3d166c4b872a02512939cf2815`؛ STATE=`47ffbb8451cdb574ce424ed9f8ddb2f433844493`؛ PLAN=`7285983a4a1b8e284c9826a87adf1c8f53b9090b`؛ CURRENT_TASK=`502d4f14984c231b4e0d325156c4fb938749df1b`.
- محدوده: فقط مستندسازی در شاخه مستقل و PR؛ بررسی GET/read-only کامنت‌ها و لینک‌های run Pullfrog. هیچ workflow dispatch، provider call، secret read/change، billing، خرید، PAPER، معامله یا تغییر Console انجام نمی‌شود.
- شواهد: CI روی head نهایی PR #119 برابر run `51048489343` با conclusion=success؛ job unit-tests و مراحل compile و unit tests موفق. Pullfrog bot در PR #119 لینک run با شناسه `13e92cff-60ca-49f1-8699-fd426f3957ec` گذاشت؛ لینک run قبلی PR #117 شناسه `fc424e9c-834d-4306-8c3b-00c0d390501b` نیز در سابقه موجود است. هر دو لینک از دسترسی فعلی قابل بازشدن نیستند؛ جزئیات مدل/مصرف/نتیجه نامعلوم است.
- شرط توقف: تا زمان مشاهده جزئیات اجرای قبلی و روشن‌شدن هزینه/سهمیه، هیچ آزمون جدید `RUN_READ_ONLY_TEST` یا provider call اجرا نشود. هیچ ادغامی بدون مجوز جداگانه انجام نشود.


### ACT-20261222-PULLFROG-PR119-POSTMERGE-AUDIT — نتیجه پس از اقدام
- PR #119 تأیید شد: closed/merged=true؛ merge commit=`debe4124d27d243751396200d6cf4ee0783f084c`. CI روی head نهایی PR `e29caa7e92e7f79748e523c31030608c27ba3b8d`، run `51048489343`، conclusion=success؛ job unit-tests و compile/test steps همگی موفق.
- پنج سند main پس از ادغام بازخوانی شدند. SHAها: PROJECT_CONTROL=`8aedb1c8a5d9782d8305f87a591f95ffb2383fce`؛ PROJECT_PLAN=`a733cfc53114cf3d166c4b872a02512939cf2815`؛ STATE=`47ffbb8451cdb574ce424ed9f8ddb2f433844493`؛ PLAN=`7285983a4a1b8e284c9826a87adf1c8f53b9090b`؛ CURRENT_TASK پیش از این مستندسازی=`502d4f14984c231b4e0d325156c4fb938749df1b`.
- کامنت Pullfrog bot روی PR #119 لینک run شناسه `13e92cff-60ca-49f1-8699-fd426f3957ec` را نشان داد؛ لینک run PR #117 شناسه `fc424e9c-834d-4306-8c3b-00c0d390501b` نیز بررسی شد. هر دو URL در دسترسی فعلی خطای عدم دسترسی دادند؛ هیچ run detail، نتیجه review، مدل واقعی، token usage یا هزینه‌ای قابل تأیید نشد.
- به همین علت آزمون جدید `RUN_READ_ONLY_TEST` dispatch نشد و هیچ provider call انجام نشد. تأیید مالک درباره خاموش‌بودن Console settings و موجودی quota رایگان فقط owner-reported باقی می‌ماند.
- `docs/CURRENT_TASK.md` به‌روزرسانی شد تا هر دو لینک run و مانع هزینه/نتیجه را ثبت کند. این شاخه فقط مستندات را تغییر می‌دهد؛ هیچ workflow، secret، permission، Console، PAPER یا trading تغییر نکرد.
- اقدام بعدی: مالک باید در داشبورد Pullfrog دو run را بازبینی و نتیجه/مدل/مصرف/هزینه را اعلام کند؛ تا آن زمان اجرای مجدد ممنوع. PR مستندسازی پس از CI قابل ارائه است؛ merge به main نیازمند مجوز جداگانه است.


## ACT-20261222-PR120-OWNER-AUTHORIZED-SQUASH-MERGE — پیش از اقدام
- زمان: 2026-12-22؛ هدف: ادغام PR #120 پس از مجوز صریح مالک.
- مجوز: مالک در پاسخ به درخواست مشخص ادغام PR #120 گفت «بله»؛ محدوده فقط همین PR با روش Squash است.
- پنج سند مرجع از main در همین نوبت بازخوانی شدند: PROJECT_CONTROL.md `8aedb1c8a5d9782d8305f87a591f95ffb2383fce`؛ PROJECT_PLAN.md `a733cfc53114cf3d166c4b872a02512939cf2815`؛ docs/STATE.md `47ffbb8451cdb574ce424ed9f8ddb2f433844493`؛ docs/PLAN.md `7285983a4a1b8e284c9826a87adf1c8f53b9090b`؛ docs/CURRENT_TASK.md `502d4f14984c231b4e0d325156c4fb938749df1b`.
- بازبینی PR: PR #120 باز، Draft، unmerged، mergeable=true؛ head=`5f19bca3c2ba83b7c61f4bdad5ad78c2c9e9fe81`؛ base=`debe4124d27d243751396200d6cf4ee0783f084c`. فقط دو فایل مستنداتی تغییر کرده‌اند: docs/CURRENT_TASK.md و reports/control_center/action_ledger.md؛ 19 additions و 2 deletions. هیچ کد اجرایی، workflow، secret، permission، Console، PAPER یا منطق معامله تغییر نکرده است.
- CI روی همین head: run `51049094926`، Control Center Tests، conclusion=success؛ job unit-tests و مراحل compile و unit tests همگی موفق.
- محدوده/ریسک: فقط PR #120 به main با Squash و expected_head_sha؛ بدون dispatch، provider call، secret access، billing، خرید، PAPER یا معامله. PR #114 و #108 دست‌نخورده.
- شرط توقف: هر تغییر در head، شکست/نامشخص‌شدن CI، از دست رفتن mergeability یا رد merge توسط GitHub یعنی توقف و گزارش؛ هیچ قاعده‌ای دور زده نمی‌شود.
- وضعیت پیش از اقدام: APPROVED_FOR_PR120_ONLY; DOCS_ONLY; CI_PASS; NO_PROVIDER_CALL; NO_SECRET/BILLING/PAPER/TRADE.


### ACT-20261222-PULLFROG-COMPACT-CONTEXT — پیش از اقدام
- زمان UTC: 2026-12-22؛ هدف: طراحی و پیاده‌سازی ساخت brief فشرده و deterministic برای Pullfrog، پس از خطای TPM در run 51050805318.
- علت: درخواست مدل openai/gpt-oss-120b برابر 13,172 توکن بود و از سقف 8,000 TPM حساب Free بیشتر شد؛ درخواست با HTTP 413 رد شد. اجرای مدل تکرار نمی‌شود.
- مجوز: اختیار مستمر مالک در PROJECT_CONTROL بخش 0 برای اصلاح مستند، شاخه/PR و آزمون غیرعملیاتی؛ پاسخ «بله» در این گفتگو برای ادامه طراحی و ساخت اصلاح کم‌حجم. ادغام PR جدید نیازمند اجازه جداگانه است.
- محدوده: فقط افزودن scripts/pullfrog_context.py و تست آن، تغییر .github/workflows/pullfrog.yml برای ساخت brief پس از checkout و پیش از Pullfrog، افزودن مسیرهای CI و به‌روزرسانی docs/CURRENT_TASK.md و همین دفتر. بدون dispatch، provider call، secret access، Console، billing، permission، PAPER یا معامله.
- طرح ایمنی: پنج سند کامل از checkout خوانده و با گیت موجود validate شوند؛ fingerprint هر پنج ثبت شود؛ فقط بخش‌های مرتبط و bounded به prompt داده شوند؛ prompt بیش از سقف محلی یا سند نامعتبر باعث توقف قبل از اجرای Pullfrog شود. مدل/سهمیه تغییر نمی‌کند و retry/fallback/paid route اضافه نمی‌شود.
- مبنای شاخه: main=90ccd420628853442c82ee7fa8e0e048891fae0b؛ branch=fix/pullfrog-compact-context-20261222.
- fingerprint پنج سند main: PROJECT_CONTROL=8aedb1c8a5d9782d8305f87a591f95ffb2383fce؛ PROJECT_PLAN=a733cfc53114cf3d166c4b872a02512939cf2815؛ docs/STATE=47ffbb8451cdb574ce424ed9f8ddb2f433844493؛ docs/PLAN=7285983a4a1b8e284c9826a87adf1c8f53b9090b؛ docs/CURRENT_TASK=4d86825421b7f0e2bc84864f4485cb9ce041bdaf.
- وضعیت پیش از اقدام: APPROVED_FOR_BRANCH_PR_CI; READ_ONLY_DESIGN; NO_PULLFROG_DISPATCH; NO_PROVIDER_CALL; NO_SECRET/BILLING/CONSOLE/PAPER/TRADE; NO_MERGE.
- شرط توقف: هر پنج سند باید در checkout CI معتبر و از یک snapshot باشند؛ هر نقص/تعارض/بودجه بیش‌ازحد، prompt بزرگ‌تر از حد تعیین‌شده، CI ناموفق یا عدم امکان اثبات جلوگیری از اجرای مدل در مرحله آماده‌سازی، به معنی توقف و گزارش است.


### ACT-20261222-PULLFROG-COMPACT-CONTEXT — نتیجه پس از اقدام
- نتیجه تغییرات: اسکریپت scripts/pullfrog_context.py و tests/test_pullfrog_context.py افزوده شدند؛ Workflow Pullfrog اکنون پس از checkout ابتدا پنج سند را کامل با گیت موجود می‌خواند/اعتبارسنجی می‌کند، fingerprintها را محاسبه می‌کند و brief فشرده را به‌عنوان prompt می‌سازد؛ ورودی آزاد prompt حذف شد. مسیرهای جدید به Control Center Tests اضافه شدند.
- کنترل‌ها: بررسی snapshot قبل/بعد از خواندن؛ استخراج sectionهای کامل و یکتا بدون truncate؛ سقف محلی 14,000 کاراکتر؛ fail-closed در سند/heading مفقود یا تکراری و عبور از بودجه؛ خروجی multiline برای GitHub Actions. اسکریپت صرفاً محلی است و هیچ provider call یا secret access ندارد.
- مستندات docs/PULLFROG_SETUP.md و docs/CURRENT_TASK.md به‌روزرسانی شدند. action_ledger پیش از تغییر ثبت شده بود.
- نتیجه برآوردی روی محتوای main: brief حدود 13,551 کاراکتر در برابر 207,921 کاراکتر محتوای کامل پنج سند؛ این عدد فقط اندازه prompt تولیدشده است و نه token count نهایی درخواست داخلی Pullfrog.
- مقایسه Git: main=90ccd420628853442c82ee7fa8e0e048891fae0b؛ branch=fix/pullfrog-compact-context-20261222؛ 7 فایل تغییرکرده، 8 commit جلوتر از main، بدون عقب‌ماندگی؛ فایل‌ها فقط Workflowهای Pullfrog/CI، اسکریپت/تست context، دو سند راهنما و ledger هستند.
- آزمون: هنوز اجرا نشده؛ CI فقط پس از ساخت PR قابل مشاهده خواهد بود. هیچ Pullfrog dispatch، Groq/provider call، secret read، billing، Console change، PAPER یا معامله انجام نشد.
- وضعیت نهایی این مرحله: IMPLEMENTED_ON_BRANCH; WAITING_FOR_PR_CI; NO_PROVIDER_CALL; NO_DISPATCH; NO_MERGE.


### ACT-20261222-PULLFROG-COMPACT-CONTEXT — نتیجه PR و CI
- PR #122 ایجاد شد: https://github.com/David212law/Price_bot/pull/122؛ Draft=true، open، unmerged؛ base main=`90ccd420628853442c82ee7fa8e0e048891fae0b`.
- CI روی head `0e4c3d5970a07efb9dde8f937d1b713f88493531` موفق شد: Control Center Tests run `51052732355`, conclusion=success؛ job unit-tests، dependency install، compile و تمام مجموعه تست‌ها موفق.
- تست اختصاصی context builder: 5/5 موفق؛ پوشش fingerprint، انتخاب sectionها، fail-closed برای سند/heading مفقود یا تکراری، prompt بیش‌ازبودجه و خروجی multiline GitHub Actions.
- این CI روی همان کد اجرایی/Workflow و اسناد task نهایی PR اجرا شد؛ commit بعدی صرفاً همین ثبت ledger است و مسیر ledger به‌تنهایی trigger CI نیست. هیچ کد یا Workflow پس از CI تغییر نکرده است.
- head فعلی branch پس از ثبت این رکورد به‌روزرسانی می‌شود؛ PR همچنان Draft می‌ماند. هیچ merge یا Pullfrog dispatch/provider call انجام نشد.
- نتیجه: IMPLEMENTED_AND_CI_PASSED; PR_OPEN_DRAFT; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/CONSOLE/PAPER/TRADE; NO_MERGE.


### ACT-20261222-PULLFROG-FIVE-FINGERPRINT-TEST — پیش از اقدام
- زمان: 2026-12-22؛ هدف: تقویت تست واحد Pullfrog compact context تا هر پنج سند اجباری را جداگانه از نظر path، character count و SHA-256 در prompt بررسی کند.
- علت: بازبینی PR #122 نشان داد تست موجود فقط SHA-256 سند docs/STATE.md را صریحاً assert می‌کند؛ عنوان تست درباره پنج fingerprint از پوشش واقعی آن گسترده‌تر است.
- مجوز: پاسخ صریح مالک «بله» برای همین اصلاح کوچک؛ اختیار مستمر بخش 0 PROJECT_CONTROL برای branch/PR و آزمون غیرعملیاتی. این مجوز شامل merge یا اجرای Pullfrog/provider نیست.
- محدوده: فقط tests/test_pullfrog_context.py و همین action ledger در شاخه مستقل؛ اجرای CI از طریق PR. بدون تغییر کد اجرایی، workflow، secret، permission، billing، Console، provider call، dispatch، PAPER یا معامله.
- مبنا: PR #122 branch head=c46ad4f6c71bc2a5df9191e7e58021a0d717cd70; شاخه اصلاحی از همین commit ساخته شد. پنج سند main در این اقدام بازخوانی شده‌اند و fingerprintهای فعلی در گزارش بازبینی ثبت شده‌اند.
- وضعیت پیش از اقدام: APPROVED_FOR_TEST_ONLY; DOCS/TEST_ONLY; NO_MERGE; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/CONSOLE/PAPER/TRADE.
- شرط توقف: تغییر head مبنا، نامعتبر بودن snapshot پنج سند، شکست CI یا نیاز به تغییر خارج از تست و ledger موجب توقف و گزارش می‌شود.


### ACT-20261222-PULLFROG-FIVE-FINGERPRINT-TEST — نتیجه پس از اقدام
- اصلاح تست انجام شد: حلقه روی REQUIRED_PROJECT_DOCUMENTS اکنون برای هر پنج سند در subTest مستقل، خط fingerprint شامل path، chars و SHA-256 مورد انتظار را در prompt بررسی می‌کند؛ assert قبلی محدود به STATE حذف شد.
- PR #123 ایجاد شد: https://github.com/David212law/Price_bot/pull/123؛ Draft و باز، base روی شاخه PR #122 قرار گرفت تا فقط تغییر test و ledger را نسبت به آن نشان دهد. PR #123 ادغام نشده است.
- CI روی commit کد/تست ed00ea5269c9f1e07b94056167dc62d2a9a39983 موفق شد: run 51053372453، Control Center Tests؛ نصب وابستگی‌ها، compile control center، compile PAPER engine و unit tests همگی success. تغییر بعدی صرفاً ثبت این نتیجه در ledger است و کد/Workflow را تغییر نمی‌دهد.
- محدوده واقعی: tests/test_pullfrog_context.py و reports/control_center/action_ledger.md؛ بدون تغییر runtime/workflow، provider call، Pullfrog dispatch، secret access، billing، Console، permission، PAPER یا معامله.
- وضعیت نهایی: TEST_FIX_CI_PASS; PR123_OPEN_DRAFT; NO_MERGE; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/CONSOLE/PAPER/TRADE.


### ACT-20261222-MERGE-PR123-INTO-PR122 — پیش از اقدام
- مجوز: مالک صریحاً اجازه داد PR #123 فقط در شاخه PR #122 ادغام شود؛ این اجازه شامل main نیست.
- مقصد دقیق: base branch fix/pullfrog-compact-context-20261222 (PR #122). مبدأ PR #123 branch fix/pullfrog-five-fingerprint-test-20261222.
- بررسی: PR #123 فقط tests/test_pullfrog_context.py و action_ledger.md را تغییر می‌دهد؛ patch بازبینی شد. CI run 51053372453 روی کد/تست commit ed00ea5269c9f1e07b94056167dc62d2a9a39983 موفق است؛ پس از آن فقط ledger تغییر کرده است. PR #123 و PR #122 هر دو open و mergeable گزارش شده‌اند.
- محدودیت: squash merge فقط به شاخه PR #122؛ هرگز main. بدون Pullfrog/provider call، dispatch، secret، billing، permission، Console، PAPER یا معامله.
- پنج سند مرجع از main در همین اقدام بازخوانی شدند: PROJECT_CONTROL=8aedb1c8a5d9782d8305f87a591f95ffb2383fce; PROJECT_PLAN=a733cfc53114cf3d166c4b872a02512939cf2815; docs/STATE=47ffbb8451cdb574ce424ed9f8ddb2f433844493; docs/PLAN=7285983a4a1b8e284c9826a87adf1c8f53b9090b; docs/CURRENT_TASK=4d86825421b7f0e2bc84864f4485cb9ce041bdaf.
- وضعیت پیش از اقدام: OWNER_APPROVED_BRANCH_ONLY_MERGE; PR123_TO_PR122; NO_MAIN_MERGE; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/CONSOLE/PAPER/TRADE.


### ACT-20261222-MERGE-PR123-INTO-PR122 — نتیجه پس از اقدام
- PR #123 با squash merge و expected_head_sha دقیق 2e02c15a4cf4ebf0d6ee8510a7fb0b098f9fd9da با موفقیت در شاخه fix/pullfrog-compact-context-20261222 ادغام شد؛ merge commit=2a0ba0b0f1a619e9287c501213f061b424246f0c.
- PR #123 بسته و merged شد؛ مقصد فقط شاخه PR #122 بود، نه main. تغییرات آن فقط تست fingerprint پنج سند و دفتر کنترل بود.
- آزمون کد/تست روی commit ed00ea5269c9f1e07b94056167dc62d2a9a39983 قبلاً با CI run 51053372453 موفق شده بود؛ merge فقط این تغییرات را به شاخه PR #122 منتقل کرد. بررسی CI تازه PR #122 پس از به‌روزرسانی شاخه در انتظار/مرحله بررسی است.
- وضعیت نهایی: PR123_MERGED_INTO_PR122_BRANCH; PR122_OPEN_DRAFT; MAIN_UNCHANGED; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/CONSOLE/PAPER/TRADE.



### ACT-20261222-MERGE-PR122-TO-MAIN — پیش از اقدام
- زمان UTC: 2026-12-22؛ هدف: ادغام PR #122 با روش squash در شاخه main.
- مجوز: مالک در همین گفتگو صریحاً پاسخ «بله» داد و ادغام همین PR #122 در main را مجاز کرد؛ این مجوز به PRهای دیگر، اجرای Pullfrog/Groq، provider call یا تغییرات دیگر تسری ندارد.
- مقصد/مبدأ: base main=90ccd420628853442c82ee7fa8e0e048891fae0b؛ PR #122 head=2d9e53d2f309c46abd3bb90336f20a3d966e2c29؛ PR باز، Draft و mergeable=true در بررسی پیش از اقدام.
- CI: run 51053807952 روی همین head دقیقاً completed/success؛ job unit-tests موفق؛ تست اختصاصی Pullfrog context شامل پنج تست موفق و تست fingerprint هر پنج سند. سایر مراحل compile و unit tests نیز موفق.
- بازبینی: diff نهایی PR #122 شامل هفت فایل در محدوده Pullfrog/CI/context builder/test/docs/ledger است؛ تغییر secret، credential، permission، billing، تنظیمات حساب، trading/PAPER logic یا adapter معاملاتی مشاهده نشد. compact context پنج سند را کامل می‌خواند/اعتبارسنجی می‌کند و سپس بخش‌های منتخب را با سقف fail-closed تولید می‌کند.
- پنج سند main و fingerprint همان snapshot: PROJECT_CONTROL=8aedb1c8a5d9782d8305f87a591f95ffb2383fce؛ PROJECT_PLAN=a733cfc53114cf3d166c4b872a02512939cf2815؛ docs/STATE=47ffbb8451cdb574ce424ed9f8ddb2f433844493؛ docs/PLAN=7285983a4a1b8e284c9826a87adf1c8f53b9090b؛ docs/CURRENT_TASK=4d86825421b7f0e2bc84864f4485cb9ce041bdaf.
- محدوده: فقط squash merge همین PR با expected_head_sha دقیق؛ پس از آن تأیید merge commit، CI و بازخوانی پنج سند از main. بدون provider call، dispatch، secret read، billing، Console change، permission change، PAPER یا معامله.
- وضعیت پیش از اقدام: OWNER_EXPLICITLY_APPROVED_PR122_MAIN_MERGE; EXACT_HEAD_CI_PASS; REVIEWED_DIFF; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/CONSOLE/PAPER/TRADE.


### ACT-20261225-PULLFROG-TOKEN-BUDGET — پیش از اقدام
- زمان: 2026-12-25؛ هدف: کاهش بیشتر prompt کنترل‌شده Pullfrog برای پایین‌آوردن ریسک عبور از سقف 8,000 TPM رایگان Groq.
- علت: لاگ کامل run 51050805318 اکنون تأیید می‌کند provider درخواست 13,172 توکنی را با خطای 413 رد کرده؛ سقف 8,000 TPM. compact-context فعلی سقف 14,000 کاراکتر دارد و برای این TPM هنوز محافظه‌کارانه نیست.
- مجوز: اختیار مستمر مالک در PROJECT_CONTROL بخش 0 برای اصلاح محدود کد/تست، شاخه/PR و CI غیرعملیاتی؛ پیام فعلی مالک تکمیل Pullfrog و ثبت اقدامات را مجاز می‌کند. هیچ dispatch/provider call یا merge به main در این مرحله مجاز نیست.
- محدوده: فقط scripts/pullfrog_context.py، tests/test_pullfrog_context.py، docs/PULLFROG_SETUP.md و این ledger در شاخه مستقل fix/pullfrog-token-budget-20261225؛ بدون تغییر workflow/permission/secret/Console/billing/PAPER/trading.
- پنج سند کامل از main همین حالا خوانده شدند؛ fingerprint blobها: PROJECT_CONTROL.md=8aedb1c8a5d9782d8305f87a591f95ffb2383fce; PROJECT_PLAN.md=a733cfc53114cf3d166c4b872a02512939cf2815; docs/STATE.md=47ffbb8451cdb574ce424ed9f8ddb2f433844493; docs/PLAN.md=7285983a4a1b8e284c9826a87adf1c8f53b9090b; docs/CURRENT_TASK.md=ed79144d1e4ed0f15816d254af84b957b13fadd5.
- طرح: حفظ خواندن کامل و validation پنج سند، اما جایگزینی excerptهای بلند با brief مالک‌محور بسیار کوتاه، درج fingerprint هر پنج سند، سقف محلی سخت‌گیرانه و fail-closed. هدف اولیه prompt<=4,500 کاراکتر است؛ این عدد تضمین سقف توکن provider نیست.
- شرط توقف: CI ناموفق، تغییر خارج از محدوده، یا نیاز به provider call/هزینه نامعلوم. هیچ retry یا paid fallback.
- وضعیت پیش از اقدام: BRANCH_CREATED; CODE/TEST/DOCS_ONLY; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/CONSOLE/PAPER/TRADE; NO_MAIN_MERGE.


### ACT-20261225-PULLFROG-TOKEN-BUDGET — نتیجه پس از اقدام
- scripts/pullfrog_context.py اکنون پس از خواندن/اعتبارسنجی کامل پنج سند، فقط مأموریت جاری STATE، کار جاری و اقدام بعدی CURRENT_TASK، سیاست Pullfrog از docs/PLAN و fingerprintهای پنج سند را به مدل می‌دهد؛ متن کامل اسناد در محیط محلی خوانده می‌شود و به مدل فرستاده نمی‌شود.
- سقف fail-closed prompt از 14,000 به 4,500 کاراکتر کاهش یافت؛ هیچ truncation، retry، provider fallback یا تغییر مدل اضافه نشد.
- tests/test_pullfrog_context.py بازنویسی شد تا fingerprint هر پنج سند، محتوای خلاصه جاری، استخراج heading، missing-doc fail-closed، budget fail-closed و multiline output را پوشش دهد.
- docs/PULLFROG_SETUP.md نیز با سقف 4,500 کاراکتر همگام شد. commitها: script=f021a84c3fab45849000f5faab98d1f5fe96727e؛ tests=1eede57902fc245cc5da8c46d500ab95a975f044؛ setup=76db7a4108467b77e54b2d39d90bc39dd7f474b5.
- این مرحله فقط code/test/docs روی شاخه است؛ CI هنوز باید اجرا شود. هیچ Pullfrog dispatch، Groq/provider call، secret read، billing، Console/permission، PAPER یا معامله انجام نشد.
- وضعیت نهایی: COMPACT_PROMPT_REDUCED_TO_4500_CHARS; WAITING_FOR_CI; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/CONSOLE/PAPER/TRADE; NO_MAIN_MERGE.


### ACT-20261225-PULLFROG-COMPACT-TEST-FIX — پیش از اقدام
- هدف: رفع شکست تست budget در PR #126 و دقیق‌کردن راهنمای نحوه ارسال context.
- شواهد: CI run 51776873565؛ 17 تست project_control موفق و 4/5 تست Pullfrog موفق؛ تست budget به‌علت افزودن متن به بخشی از CURRENT_TASK که در prompt انتخاب نمی‌شود، خطا را ایجاد نکرد. این خطای fixture/test است، نه شکست runtime.
- محدوده: فقط tests/test_pullfrog_context.py و docs/PULLFROG_SETUP.md در شاخه fix/pullfrog-token-budget-20261225؛ بدون تغییر کد اجرایی/Workflow/provider/secret/billing/Console/PAPER/trading.
- مجوز: اختیار مستمر مالک برای اصلاح تست/مستندات و CI غیرعملیاتی در PROJECT_CONTROL بخش 0 و درخواست جاری برای تکمیل Pullfrog؛ بدون merge به main یا dispatch.
- پنج سند کامل main بازخوانی شدند؛ fingerprintها: PROJECT_CONTROL.md=8aedb1c8a5d9782d8305f87a591f95ffb2383fce; PROJECT_PLAN.md=a733cfc53114cf3d166c4b872a02512939cf2815; docs/STATE.md=47ffbb8451cdb574ce424ed9f8ddb2f433844493; docs/PLAN.md=7285983a4a1b8e284c9826a87adf1c8f53b9090b; docs/CURRENT_TASK.md=ed79144d1e4ed0f15816d254af84b957b13fadd5.
- اصلاح برنامه‌ریزی‌شده: بزرگ‌کردن بخش واقعاً منتخب Pullfrog policy در fixture تا budget از حد بگذرد؛ اصلاح راهنما تا فقط snippetهای مأموریت/کار/اقدام بعدی و سیاست Pullfrog را شرح دهد.
- وضعیت پیش از اقدام: TEST_FIX_ONLY; DOCS_ONLY; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/CONSOLE/PAPER/TRADE; NO_MAIN_MERGE.


### ACT-20261225-PULLFROG-COMPACT-TEST-FIX — نتیجه پس از اقدام
- علت تست: fixture متن اضافه را به بخش CURRENT_TASK خارج از snippet انتخاب‌شده می‌افزود؛ بنابراین build_prompt به‌درستی آن را وارد prompt نمی‌کرد و تست budget fail نمی‌شد.
- اصلاح: متن حجیم اکنون به بخش واقعی انتخاب‌شده در docs/PLAN.md fixture افزوده می‌شود؛ تست همچنان بررسی می‌کند prompt بدون truncate از سقف عبور کند و fail-closed شود.
- docs/PULLFROG_SETUP.md اصلاح شد تا دقیقاً مشخص کند همه پنج سند کامل محلی خوانده می‌شوند اما فقط snippetهای mission/task/next action/Pullfrog policy و fingerprintها به مدل می‌رسند.
- commits: preledger=4407003737037eb2340109406d81bc9af95c49fe؛ test=1b61b5e9c5647d4495862b9a7b28dfad5fcf3bbc؛ setup=a0567675fbec1c8ddcb630ae59fced6c63b1cf50.
- هیچ provider call، Pullfrog dispatch، secret، billing، Console، PAPER یا معامله انجام نشد. CI مجدد باید روی head جدید اجرا شود.
- وضعیت: TEST_FIX_COMMITTED; WAITING_FOR_CI; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/CONSOLE/PAPER/TRADE; NO_MAIN_MERGE.


### ACT-20261225-PULLFROG-TOKEN-BUDGET — CI result
- PR #126: https://github.com/David212law/Price_bot/pull/126؛ head آزموده‌شده ba01bcfa65ae9570aadf6e036a52aa56316a8322؛ CI run 51777010032، Control Center Tests، completed/success.
- Job unit-tests موفق؛ checkout، setup Python، نصب وابستگی‌های PAPER، compile کنترل‌سنتر، compile موتور پژوهش و اجرای همه تست‌ها success.
- CI روی کد و تست جدید انجام شده؛ تغییر بعدی فقط ثبت این رکورد در ledger است. این موفقیت فقط صحت تست/compile را نشان می‌دهد و TPM یا اجرای provider را اثبات نمی‌کند.
- وضعیت: CODE_TEST_CI_PASS; PR126_OPEN_DRAFT; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/CONSOLE/PAPER/TRADE; NO_MAIN_MERGE.


### ACT-20261225-PULLFROG-LIVE-CONTEXT-BUDGET-TEST — پیش از اقدام
- هدف: افزودن آزمون یکپارچه غیرعملیاتی که پنج سند واقعی مخزن را کامل بخواند/اعتبارسنجی کند و اندازه prompt واقعی را زیر 4,500 کاراکتر اثبات کند؛ تست fixture به‌تنهایی این موضوع را ثابت نمی‌کند.
- محدوده: فقط tests/test_pullfrog_context.py و action_ledger.md در شاخه fix/pullfrog-token-budget-20261225؛ بدون تغییر workflow اجرایی یا کد provider.
- مجوز: اختیار مستمر مالک برای تست/CI غیرعملیاتی و تکمیل Pullfrog در PROJECT_CONTROL بخش 0؛ بدون dispatch/provider call/secret/billing/Console/permission/PAPER/trading/merge main.
- پنج سند کامل main در همین نوبت خوانده شدند؛ fingerprintها: PROJECT_CONTROL=8aedb1c8a5d9782d8305f87a591f95ffb2383fce؛ PROJECT_PLAN=a733cfc53114cf3d166c4b872a02512939cf2815؛ docs/STATE=47ffbb8451cdb574ce424ed9f8ddb2f433844493؛ docs/PLAN=7285983a4a1b8e284c9826a87adf1c8f53b9090b؛ docs/CURRENT_TASK=ed79144d1e4ed0f15816d254af84b957b13fadd5.
- محاسبه read-only روی snapshot فعلی main: prompt با منطق PR #126 برابر 2,437 کاراکتر است؛ سقف 4,500. آزمون دائمی به CI افزوده می‌شود تا این فرض در تغییرات آینده regress نشود.
- وضعیت پیش از اقدام: TEST_ONLY; LIVE_DOC_PROMPT_ESTIMATE=2437; LIMIT=4500; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/CONSOLE/PAPER/TRADE; NO_MAIN_MERGE.


### ACT-20261225-PULLFROG-LIVE-CONTEXT-BUDGET-TEST — نتیجه پس از اقدام
- تست tests/test_pullfrog_context.py اکنون read_required_project_documents را روی ریشه checkout واقعی CI اجرا می‌کند، هر پنج سند را با گیت پروژه می‌خواند/اعتبارسنجی می‌کند، سپس build_prompt واقعی را اجرا و سقف 4,500 کاراکتر را assert می‌کند.
- برآورد مستقل snapshot فعلی main برابر 2,437 کاراکتر از سقف 4,500 است؛ تست CI این شرط را در هر تغییر آینده دوباره بررسی می‌کند.
- commit تست=1ba041150ab3b9b51d980865b542810bbe511b61؛ ثبت پیشینی ledger=71178cea0c69464feef1009ae1b44637b8f68585.
- این تغییر فقط تست است؛ هیچ provider call، Pullfrog dispatch، secret read، billing، Console/permission، PAPER، معامله یا merge به main انجام نشد. CI جدید PR #126 باید روی head جدید اجرا شود.
- وضعیت: LIVE_CONTEXT_TEST_ADDED; WAITING_FOR_CI; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/CONSOLE/PAPER/TRADE; NO_MAIN_MERGE.


### ACT-20261225-PULLFROG-LIVE-CONTEXT-BUDGET-TEST — CI نتیجه
- PR #126 head نهایی این آزمون=6c524e2d76b49a4543e9513e4c7c35515d0d6b66؛ CI run 51779162015 با conclusion=success تکمیل شد.
- Job unit-tests، نصب وابستگی‌ها، هر دو compile و اجرای تست‌ها success شدند؛ تست جدید current_repository_documents_fit_compact_budget نیز در مجموعه تست‌ها اجرا شد.
- این نتیجه صحت CI و عبور prompt فعلی از سقف محلی را نشان می‌دهد؛ اجرای مدل Pullfrog، سهمیه حساب یا هزینه runهای قبلی را ثابت نمی‌کند.
- وضعیت: LIVE_CONTEXT_CI_PASS; PR126_OPEN_DRAFT; QUOTA_AND_PRIOR_RUN_COST_UNKNOWN; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/CONSOLE/PAPER/TRADE; NO_MAIN_MERGE.


### ACT-20261225-PR125-REBASE-RECOVERY — پیش از اقدام
- هدف: بازپایه‌گذاری همگام‌سازی اسناد PR #125 پس از ادغام موفق PR #126 و رفع تداخل action_ledger.
- شواهد: PR #126 با Squash در main ادغام شد؛ merge commit=3986247c5e7b6c28d0c00722e5d1012a35f8f0d1. PR #125 پس از این ادغام diverged و mergeable=false شد؛ compare main...branch وضعیت diverged، ahead=34 و behind=1 را نشان داد. تداخل عمدتاً ناشی از تغییرات موازی action_ledger است.
- محدوده: شاخه مستقل docs/pullfrog-state-sync-post-pr126-20261225 از main فعلی؛ انتقال مستندات/تست‌های غیرعملیاتی PR #125 به شاخه جدید، حفظ تاریخچه هر دو ledger و ثبت نتیجه. بدون تغییر Workflow اجرایی، provider call، dispatch، secret، billing، Console، permission، PAPER یا معامله.
- مجوز: تأیید مالک برای ترتیب ادغام PR #126 سپس PR #125؛ اختیار مستمر برای مستندسازی/شاخه/PR و CI غیرعملیاتی. هیچ provider call یا تغییر امنیتی مجاز نیست.
- پنج سند کامل main پس از ادغام #126 بازخوانی شدند؛ fingerprintها: PROJECT_CONTROL=8aedb1c8a5d9782d8305f87a591f95ffb2383fce؛ PROJECT_PLAN=a733cfc53114cf3d166c4b872a02512939cf2815؛ docs/STATE=47ffbb8451cdb574ce424ed9f8ddb2f433844493؛ docs/PLAN=7285983a4a1b8e284c9826a87adf1c8f53b9090b؛ docs/CURRENT_TASK=ed79144d1e4ed0f15816d254af84b957b13fadd5.
- وضعیت پیش از اقدام: PR126_MERGED; PR125_DIVERGED; NEW_BRANCH_FROM_CURRENT_MAIN; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/CONSOLE/PAPER/TRADE.
STATE-RECOVERY — پیش از اقدام
- زمان: 2026-12-25؛ هدف: بازیابی ضدفراموشی و همگام‌سازی STATE/CURRENT_TASK/PROJECT_PLAN با وضعیت واقعی PRها و Pullfrog.
- علت: اسناد main هنوز PR #122 را باز و Draft می‌دانند، درحالی‌که GitHub PR #122 را merged نشان می‌دهد؛ وضعیت اجرای Pullfrog نیز با شواهد جدید باید دقیق ثبت شود.
- مجوز: اختیار مستمر مالک در PROJECT_CONTROL بخش 0 برای بازیابی مستندسازی، شاخه/PR و CI غیرعملیاتی؛ پیام فعلی مالک تکمیل Pullfrog و ثبت همه اقدامات را تأیید می‌کند. این اقدام صرفاً مستندسازی است و مجوز merge به main یا اجرای provider نمی‌دهد.
- محدوده: فقط docs/STATE.md، docs/CURRENT_TASK.md، PROJECT_PLAN.md و همین action_ledger.md در شاخه مستقل docs/pullfrog-current-state-sync-20261225؛ بدون تغییر workflow، کد اجرایی، secret، permission، Console، billing، provider call، Pullfrog dispatch، PAPER یا معامله.
- شواهد: PR #122 merged در commit 765fd660a5df16b58da2e7cb7110c7db150aacb9؛ PR #123 merged فقط در شاخه PR #122 و تغییر تست fingerprint در PR #122 موجود است. PR #121 همچنان Draft/open/unmerged با head 2ab2ad5757fb5ec6e475d03aa5447d79cbcb1ac3 است. Pullfrog trial run 51050805318 در GitHub Actions شکست خورده؛ job read-only failure، مرحله Pullfrog failure؛ شواهد قبلی نشان HTTP 413 و درخواست 13,172 توکن در برابر 8,000 TPM.
- Pullfrog run links مربوط به PRهای #117، #119 و #123 از این اتصال قابل دسترسی نیستند؛ هیچ مصرف/هزینه یا موفقیت مدل از آن‌ها قابل تأیید نیست. سهمیه و تنظیمات Console فقط طبق اعلام قبلی مالک شناخته می‌شوند و اکنون مستقلاً قابل تأیید نیستند.
- شرط توقف: تا روشن‌شدن هزینه/مصرف اجرای قبلی و سهمیه جاری رایگان، هیچ Pullfrog dispatch یا provider call انجام نشود؛ در صورت هزینه نامعلوم/429/quota/billing توقف امن. PRها فقط با CI و مجوز مربوطه؛ هیچ merge به main در این اقدام.
- وضعیت پیش از اقدام: DOCS_RECOVERY_ONLY; BRANCH_CREATED; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/CONSOLE/PAPER/TRADE; NO_MAIN_MERGE.


### ACT-20261225-PULLFROG-STATE-RECOVERY — نتیجه پس از اقدام
- شاخه مستقل docs/pullfrog-current-state-sync-20261225 از main ساخته شد؛ commitهای مستندسازی: ledger pre-action=7918ae2399d94b9f3c6237a39659a5d60f6f1a22؛ STATE=708bb3cff629aa8ad573caff8d1dad9d4d3f15d4؛ CURRENT_TASK=6a51a70a080c603db0cedc62785d678a000aaf5f؛ PROJECT_PLAN=a9cf639ecde96c84b7bf9b294eaea708c6711e39.
- STATE بازنویسی و زیر 50 خط نگه داشته شد؛ CURRENT_TASK اکنون فقط یک کار جاری و یک اقدام بعدی دارد؛ G12 در PROJECT_PLAN با وضعیت واقعی PRها و Pullfrog همگام شد.
- Workflow و کد اجرایی دست‌نخورده ماندند. هیچ Pullfrog dispatch، provider call، Groq request، secret read، billing، Console/permission change، PAPER یا معامله انجام نشد.
- تلاش برای مشاهده سه لینک Pullfrog run در PRهای #117/#119/#123 ناموفق بود؛ هر سه URL از ابزار وب قابل دسترسی نیستند. بنابراین token usage، هزینه و نتیجه آن runها همچنان نامعلوم است.
- run 51050805318 در GitHub Actions: job read-only completed/failure؛ step اجرای Pullfrog failure. CI run 51053807952 روی کد اصلاح context completed/success، اما این فقط CI است نه provider test.
- نتیجه: DOCS_SYNCED_ON_BRANCH; WAITING_FOR_PR_CI; PULLFROG_COST_AND_QUOTA_UNVERIFIED; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/CONSOLE/PAPER/TRADE; NO_MAIN_MERGE.


### ACT-20261225-STATE-VALIDATOR-COMPAT — پیش از اقدام
- هدف: رفع شکست CI در PR #125 پس از بازنویسی STATE؛ علت محتمل حذف نشانگرهای دقیق الزامی validator برای PAPER و سبد رژیم جاری.
- محدوده: فقط docs/STATE.md و action_ledger.md در شاخه docs/pullfrog-current-state-sync-20261225؛ بدون تغییر کد/Workflow/provider/secret/billing/Console/PAPER/trading.
- مجوز: اختیار مستمر مالک برای اصلاح مستندات و CI غیرعملیاتی در PROJECT_CONTROL بخش 0؛ پیام جاری تکمیل Pullfrog و ثبت اقدامات را پوشش می‌دهد. بدون merge به main.
- پنج سند main پیش از اقدام بازخوانی شدند؛ fingerprintها: PROJECT_CONTROL.md=8aedb1c8a5d9782d8305f87a591f95ffb2383fce; PROJECT_PLAN.md=a733cfc53114cf3d166c4b872a02512939cf2815; docs/STATE.md=47ffbb8451cdb574ce424ed9f8ddb2f433844493; docs/PLAN.md=7285983a4a1b8e284c9826a87adf1c8f53b9090b; docs/CURRENT_TASK.md=ed79144d1e4ed0f15816d254af84b957b13fadd5.
- شواهد: PR #125 CI run 51776725385 conclusion=failure؛ جزئیات job از GitHub API این اتصال 404 برگرداند. با توجه به قرارداد validator، STATE باید شامل نشانگرهای دقیق «هیچ معامله واقعی مجاز نیست» و «فقط سبد رژیم جاری فعال باشد» باشد؛ اصلاح صرفاً بازگرداندن این عبارات است.
- وضعیت پیش از اقدام: DOCS_ONLY; CI_FAILURE_REMEDIATION; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/CONSOLE/PAPER/TRADE; NO_MAIN_MERGE.


### ACT-20261225-STATE-VALIDATOR-COMPAT — نتیجه پس از اقدام
- docs/STATE.md مأموریت را با دو نشانگر دقیق موردنیاز validator همگام کرد: «هیچ معامله واقعی مجاز نیست» و «فقط سبد رژیم جاری فعال باشد»؛ STATE همچنان 37 خط است.
- commit اصلاح STATE=912b8d18a0c6ca46d46123bbe24279112650e609؛ ledger pre-action=b4554b49002d661285eac9dfc17006b5200edbaa.
- CI قبلی PR #125 run 51776725385 failure ثبت شد؛ GitHub API برای دریافت jobs آن run 404 داد، بنابراین علت دقیق log-verified نیست و این اصلاح بر مبنای قرارداد validator انجام شد.
- هیچ provider call، Pullfrog dispatch، secret، billing، Console، PAPER یا معامله انجام نشد؛ PR #125 همچنان بدون merge است.
- وضعیت: STATE_MARKERS_RESTORED; WAITING_FOR_CI_RETRY; NO_PROVIDER_CALL; NO_DISPATCH; NO_MAIN_MERGE.


### ACT-20261225-CURRENT-DATE-TEST-FIX — پیش از اقدام
- هدف: رفع خطای تاریخ در CI PR #125.
- شواهد: run 51776945055؛ 17 تست اجرا شد، 16 موفق و test_repository_reference_documents_fit_source_read_budget خطا داد، چون test آن را با today=2026-12-22 اجرا می‌کند ولی docs/STATE اکنون 2026-12-25 است (STATE date in the future).
- محدوده: فقط tests/test_project_control.py و action_ledger.md در شاخه docs/pullfrog-current-state-sync-20261225؛ تغییر فقط تاریخ ثابت fixture به date.today() برای آزمون محتوای جاری repository.
- مجوز: اختیار مستمر مالک برای تست/CI غیرعملیاتی و اصلاح مستندات؛ درخواست جاری تکمیل Pullfrog و ثبت اقدامات. بدون merge main یا provider call.
- پنج سند کامل main بازخوانی شدند؛ fingerprintها: PROJECT_CONTROL.md=8aedb1c8a5d9782d8305f87a591f95ffb2383fce; PROJECT_PLAN.md=a733cfc53114cf3d166c4b872a02512939cf2815; docs/STATE.md=47ffbb8451cdb574ce424ed9f8ddb2f433844493; docs/PLAN.md=7285983a4a1b8e284c9826a87adf1c8f53b9090b; docs/CURRENT_TASK.md=ed79144d1e4ed0f15816d254af84b957b13fadd5.
- وضعیت پیش از اقدام: TEST_FIX_ONLY; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/CONSOLE/PAPER/TRADE; NO_MAIN_MERGE.


### ACT-20261225-CURRENT-DATE-TEST-FIX — نتیجه پس از اقدام
- tests/test_project_control.py اکنون برای آزمون source-read-budget از date.today() استفاده می‌کند، نه تاریخ ثابت 2026-12-22؛ بنابراین STATE معتبر با تاریخ روز CI به‌اشتباه آینده تلقی نمی‌شود.
- commit test=86d1f1ac7c6e155abb914dd82a39a4cb1ffd82f0؛ preledger=dff160b4d0c70eec793fa3a03c8e70ff7e387842.
- هیچ کد اجرایی، Workflow، provider، secret، billing، Console، PAPER یا معامله تغییر نکرد. CI جدید PR #125 باید روی head جدید اجرا شود.
- وضعیت: TEST_DATE_FIX_COMMITTED; WAITING_FOR_CI; NO_PROVIDER_CALL; NO_DISPATCH; NO_MAIN_MERGE.


### ACT-20261225-STATE-REQUIRED-HEADING — پیش از اقدام
- هدف: رفع خطای دوم CI در PR #125.
- شواهد: run 51777058867؛ 17 تست اجرا شد؛ test_repository_reference_documents_fit_source_read_budget خطا داد، چون validator heading دقیق «## فایل‌های اجباری برای مطالعه» را در docs/STATE.md لازم دارد. heading جدید «## فایل‌های اجباری» با آن سازگار نیست.
- محدوده: فقط docs/STATE.md و action_ledger.md در شاخه docs/pullfrog-current-state-sync-20261225؛ بازگرداندن عنوان الزامی بدون تغییر محتوا/سیاست.
- مجوز: اختیار مستمر مالک برای مستندسازی و CI غیرعملیاتی؛ درخواست جاری تکمیل Pullfrog و ثبت اقدامات. بدون merge main یا provider call.
- پنج سند کامل main بازخوانی شدند؛ fingerprintها: PROJECT_CONTROL.md=8aedb1c8a5d9782d8305f87a591f95ffb2383fce; PROJECT_PLAN.md=a733cfc53114cf3d166c4b872a02512939cf2815; docs/STATE.md=47ffbb8451cdb574ce424ed9f8ddb2f433844493; docs/PLAN.md=7285983a4a1b8e284c9826a87adf1c8f53b9090b; docs/CURRENT_TASK.md=ed79144d1e4ed0f15816d254af84b957b13fadd5.
- وضعیت پیش از اقدام: DOCS_ONLY; VALIDATOR_COMPAT_FIX; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/CONSOLE/PAPER/TRADE; NO_MAIN_MERGE.


### ACT-20261225-STATE-REQUIRED-HEADING — نتیجه پس از اقدام
- docs/STATE.md عنوان دقیق «## فایل‌های اجباری برای مطالعه» را بازیابی کرد؛ سایر محتوای STATE بدون تغییر ماند.
- commit STATE=216def2f085698610f4f9e80141c3cf16426f8c5؛ preledger=8b4e0c8553dca65e4d09001dec4b904a4227e89c.
- هیچ کد اجرایی، Workflow، provider، secret، billing، Console، PAPER یا معامله تغییر نکرد. CI جدید PR #125 باید روی head جدید اجرا شود.
- وضعیت: REQUIRED_HEADING_RESTORED; WAITING_FOR_CI; NO_PROVIDER_CALL; NO_DISPATCH; NO_MAIN_MERGE.


### ACT-20261225-PULLFROG-STATE-RECOVERY — CI نتیجه نهایی
- پس از اصلاح نشانگرهای STATE و تاریخ تست، CI run 51777154655 روی کد/اسناد head `8ed3bb0ff868e8517b7275fcd5c4728971e7c1bd` با conclusion=success تکمیل شد.
- Job unit-tests، نصب وابستگی‌ها، دو مرحله compile و همه تست‌ها success شدند. دو CI شکست‌خورده قبلی نیز با شواهد و اصلاحاتشان در همین ledger حفظ شدند.
- تغییر پس از CI صرفاً ثبت همین نتیجه در ledger است؛ کد/تست/STATE پس از head آزموده‌شده تغییر نکرده است.
- وضعیت: DOCS_SYNC_CI_PASS; PR125_OPEN_DRAFT; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/CONSOLE/PAPER/TRADE; NO_MAIN_MERGE.


### ACT-20261225-GROQ-QUOTA-ALTERNATIVE-AUDIT — پیش از اقدام
- هدف: یافتن راه غیرمتکی به دسترسی مرورگری Groq Console برای تشخیص سهمیه/مصرف، و تعیین امکان ادامه امن Pullfrog.
- محدوده: فقط ممیزی read-only اسناد main، متادیتای PR و لاگ GitHub Actions، به‌علاوه مستندات عمومی رسمی Groq و Pullfrog؛ بدون provider call، dispatch، secret read، billing، Console/permission، PAPER یا معامله.
- مجوز: اختیار مستمر مستندسازی/ممیزی read-only در PROJECT_CONTROL.md بخش 0؛ پیام جاری مالک برای تکمیل Pullfrog و ثبت همه اقدامات. بدون merge به main.
- پنج سند کامل از main خوانده شدند؛ fingerprintها: PROJECT_CONTROL.md=8aedb1c8a5d9782d8305f87a591f95ffb2383fce (151522 chars)؛ PROJECT_PLAN.md=a733cfc53114cf3d166c4b872a02512939cf2815؛ docs/STATE.md=47ffbb8451cdb574ce424ed9f8ddb2f433844493؛ docs/PLAN.md=7285983a4a1b8e284c9826a87adf1c8f53b9090b؛ docs/CURRENT_TASK.md=ed79144d1e4ed0f15816d254af84b957b13fadd5.
- وضعیت PRها در زمان ممیزی: #125 و #126 باز، Draft، mergeable=true، ادغام‌نشده؛ CIهای ثبت‌شده قبلی موفق‌اند، اما Pullfrog model run موفق نیست.
- شواهد: job مربوط به run 51050805318 در GitHub Actions completed/failure؛ لاگ نشان می‌دهد workflow مدل Groq را فراخوانده، push و shell disabled بوده‌اند؛ جزئیات قبلی ثبت‌شده در CURRENT_TASK/ledger خطای HTTP 413 برای 13,172 tokens در برابر 8,000 TPM است. سه لینک run در Pullfrog platform قبلاً از این اتصال قابل‌دسترسی نبودند؛ هزینه و مصرف آن‌ها نامعلوم است.
- مستندات رسمی عمومی: Groq برای openai/gpt-oss-120b در Free Plan سقف پایه 10 RPM، 100 RPD، 8K TPM و 200K TPD منتشر می‌کند؛ مقدار دقیق سازمان در Limits page حساب دیده می‌شود. مستندات می‌گویند remaining-token و remaining-request در response headers ارائه می‌شوند؛ این نیازمند یک درخواست API است. Pullfrog Free plan مدل‌توکن را شامل نمی‌شود؛ مصرف مدل جداگانه است.
- تصمیم پیش از اقدام: هیچ inference/API request، dispatch یا retry انجام نشود تا هزینه اجرای قبلی و سهمیه/هزینه فعلی حساب بدون ابهام تأیید شوند. فقط ثبت و ممیزی read-only مجاز است.
- وضعیت: QUOTA_AUDIT_READ_ONLY; ACCOUNT_REMAINING_QUOTA_UNKNOWN; PRIOR_RUN_COST_UNKNOWN; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/CONSOLE/PAPER/TRADE; NO_MAIN_MERGE.


### ACT-20261225-GROQ-QUOTA-ALTERNATIVE-AUDIT — نتیجه پس از اقدام
- ثبت پیشینی این ممیزی در commit ledger=`c64360b05589bcb32ecd2f504890fd845e661a7c` انجام شد.
- راه مستقلِ بدون دسترسی به Groq Console و بدون درخواست از API برای خواندن سهمیه باقی‌مانده حساب پیدا نشد. مستندات رسمی فقط دو راه را مستند می‌کنند: مشاهدهٔ مقدار دقیق در Groq Console → Limits/Usage، یا خواندن هدرهای remaining از پاسخ API؛ روش دوم مستلزم ارسال درخواست به provider است و نمی‌تواند پیش از احراز هزینه اجرا شود.
- سقف پایه منتشرشده برای Groq Free / openai/gpt-oss-120b برابر 8K TPM و 200K TPD است؛ این فقط سقف پایه عمومی است، نه مقدار باقی‌مانده حساب و نه تأیید رایگان‌بودن یا صفر بودن هزینه اجراهای قبلی.
- Pullfrog Free هزینهٔ مدل را پوشش نمی‌دهد؛ بنابراین «رایگان بودن Pullfrog» به معنی رایگان بودن inference نیست.
- نتیجه: هیچ راه امن و مستقل برای اثبات current remaining quota و prior-run cost از اتصال فعلی وجود ندارد. PR #125 و #126 باز/Draft/mergeable و ادغام‌نشده باقی ماندند. هیچ provider call، API inference، dispatch، retry، secret read، billing، Console/permission change، PAPER یا معامله انجام نشد.
- اقدام بعدی ایمن: نگه‌داشتن Pullfrog در حالت دستی/read-only و غیرفعال ماندن هر trigger خودکار؛ تا زمانی که Usage/Limits یا شواهد رسمی هزینه و quota قابل‌دسترسی شود، هیچ مدل‌اجرا انجام نشود. تکمیل عملیاتی Pullfrog هنوز PASS نیست.
- وضعیت نهایی: QUOTA_AUDIT_RECORDED; ACCOUNT_REMAINING_QUOTA_UNKNOWN; PRIOR_RUN_COST_UNKNOWN; PULLFROG_NOT_ACCEPTED; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/CONSOLE/PAPER/TRADE; NO_MAIN_MERGE.


### ACT-20261225-PR125-DOC-CONSISTENCY — پیش از اقدام
- هدف: رفع ناسازگاری در اسناد شاخه PR #125؛ STATE و G12 هنوز سقف 14,000 chars را به‌عنوان وضعیت جاری توصیف می‌کنند، در حالی که PR #126 پیشنهاد 4,500 chars دارد. همچنین وضعیت CI دو PR باید با runهای دقیق ثبت شود.
- محدوده: فقط docs/STATE.md، PROJECT_PLAN.md، docs/CURRENT_TASK.md و action_ledger.md در شاخه docs/pullfrog-current-state-sync-20261225؛ هیچ تغییر Workflow، کد اجرایی، secret، billing، Console، permission، PAPER یا trading.
- مجوز: اختیار مستمر مستندسازی و CI غیرعملیاتی در PROJECT_CONTROL بخش 0 و درخواست جاری مالک برای تکمیل کار و ثبت اقدامات؛ بدون merge به main.
- پنج سند کامل از main همین مرحله بازخوانی شدند؛ fingerprintها: PROJECT_CONTROL.md=8aedb1c8a5d9782d8305f87a591f95ffb2383fce؛ PROJECT_PLAN.md=a733cfc53114cf3d166c4b872a02512939cf2815؛ docs/STATE.md=47ffbb8451cdb574ce424ed9f8ddb2f433844493؛ docs/PLAN.md=7285983a4a1b8e284c9826a87adf1c8f53b9090b؛ docs/CURRENT_TASK.md=ed79144d1e4ed0f15816d254af84b957b13fadd5.
- شواهد: PR #125 head پیش از اقدام=4d2207ff7ba726a520b629beb6dab106c08c0e28؛ CI run 51777899529 completed/success. PR #126 head=2912907a7e175257a5160198b3b5891a214b349c؛ CI run 51777102291 completed/success. این‌ها فقط CI هستند، نه اجرای مدل.
- طرح اصلاح: در STATE/G12 سقف 14,000 را به‌عنوان وضعیت main نگه داریم و PR #126 با 4,500 را صرفاً تغییر پیشنهادی/منتظر merge بنویسیم؛ هزینه و سهمیه Groq نامعلوم بماند؛ اقدام بعدی صرفاً حل blocker مشاهده‌پذیری و عدم provider call تا روشن‌شدن آن باشد.
- وضعیت پیش از اقدام: DOCS_ONLY; PR125_CI_PASS; PR126_CI_PASS; QUOTA_AND_PRIOR_COST_UNKNOWN; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/CONSOLE/PAPER/TRADE; NO_MAIN_MERGE.


### ACT-20261225-PR125-DOC-CONSISTENCY — نتیجه پس از اقدام
- ثبت پیشینی در commit=`ccceb3e429b325f886d7776513a6d79ae11e5807` انجام شد.
- docs/STATE.md اصلاح شد: main همچنان سقف 14,000 chars دارد؛ PR #126 با سقف پیشنهادی 4,500 chars تا زمان merge صرفاً پیشنهاد است؛ ممیزی quota و نامعلوم‌بودن هزینه اجراهای قبلی ثبت شد.
- PROJECT_PLAN.md بخش G12 با وضعیت واقعی PR #125/#126، CIهای موفق و مانع هزینه/quota همگام شد.
- docs/CURRENT_TASK.md وضعیت و اقدام بعدی را دقیق کرد: هیچ provider/API request یا dispatch تا روشن‌شدن هزینه قبلی و quota انجام نشود.
- commitهای سندی: STATE=`832c724aee0d8bee6bf585bbe8230a3bbdfc721c`؛ PROJECT_PLAN=`3f7762e282ba52bee2c750b0225dcdacc1c6ff0f`؛ CURRENT_TASK=`9fbc5cf77550ef823d35fc84bfa35ab420ea7811`.
- CI قبلی روی head پیش از این اصلاحات موفق بود (PR #125 run 51777899529)، اما تغییرات سندی جدید باید روی head نهایی دوباره CI شوند. PR #125 همچنان Draft و merge نشده است.
- هیچ کد اجرایی، Workflow، secret، billing، Console، permission، provider call، dispatch، PAPER یا معامله تغییر/اجرا نشد. هیچ merge به main انجام نشد.
- وضعیت: DOCS_SYNCED_ON_PR125_BRANCH; WAITING_FOR_FINAL_CI; QUOTA_AND_PRIOR_COST_UNKNOWN; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/CONSOLE/PAPER/TRADE; NO_MAIN_MERGE.


### ACT-20261225-PR125-CI-HEAD-SYNC — پیش از اقدام
- هدف: همگام‌سازی اسناد PR #125 با اجرای CI جدید روی head فعلی و رفع شناسه/head قدیمی CI.
- محدوده: فقط PROJECT_PLAN.md، docs/STATE.md، docs/CURRENT_TASK.md و action_ledger.md در شاخه docs/pullfrog-current-state-sync-20261225؛ بدون تغییر کد/Workflow/secret/Console/permission/billing/provider/PAPER/trading.
- مجوز: اختیار مستمر مستندسازی و CI غیرعملیاتی طبق PROJECT_CONTROL بخش 0؛ بدون merge به main و بدون provider call/dispatch.
- پنج سند کامل main در همین نوبت خوانده شدند؛ fingerprintها: PROJECT_CONTROL=8aedb1c8a5d9782d8305f87a591f95ffb2383fce؛ PROJECT_PLAN=a733cfc53114cf3d166c4b872a02512939cf2815؛ docs/STATE=47ffbb8451cdb574ce424ed9f8ddb2f433844493؛ docs/PLAN=7285983a4a1b8e284c9826a87adf1c8f53b9090b؛ docs/CURRENT_TASK=ed79144d1e4ed0f15816d254af84b957b13fadd5.
- شواهد: PR #125 فعلی head=59c4fb53218488e32bada80d8367bae136535d46؛ CI run 51778539780 completed/success روی همین head؛ job unit-tests و مراحل compile/tests همگی success. PR #126 head=2912907a7e175257a5160198b3b5891a214b349c؛ CI run 51777102291 completed/success. هیچ‌یک به معنی موفقیت اجرای مدل نیست.
- وضعیت پیش از اقدام: DOCS_ONLY; PR125_EXACT_HEAD_CI_PASS; PR126_CI_PASS; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/CONSOLE/PAPER/TRADE; NO_MAIN_MERGE.


### ACT-20261225-PR125-CI-HEAD-SYNC — نتیجه پس از اقدام
- head پیش از اقدام PR #125 برابر 59c4fb53218488e32bada80d8367bae136535d46 بود و CI run 51778539780 روی همین head completed/success ثبت شد؛ job unit-tests و مراحل compile و test همگی موفق بودند.
- PROJECT_PLAN.md، docs/STATE.md و docs/CURRENT_TASK.md به‌روزرسانی شدند تا head/CI دقیق را ثبت کنند و تصریح شود CI موفق معادل اجرای موفق Pullfrog/model نیست.
- commitهای سندی: PROJECT_PLAN=54df4b9e3b3e088e681e8f2badb583b7afcd89ea؛ STATE=afa66e0788287e81fa07ed065d0494b083bfc406؛ CURRENT_TASK=8727fb01fad26768cacd3e7309fd5943e370cc67؛ ثبت پیشینی ledger=2036eeb8547233096f21546e234bce085959771c.
- بازخوانی پس از نوشتن انجام شد؛ هر سه متن جدید در شاخه موجود است. PR #125 هنوز Draft/open/unmerged است. هیچ provider call، Pullfrog dispatch، secret read، billing، Console/permission change، PAPER، معامله یا merge به main انجام نشد.
- وضعیت: DOCS_AND_LEDGER_SYNCED; PR125_EXACT_HEAD_CI_PASS; QUOTA_AND_PRIOR_RUN_COST_UNKNOWN; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/CONSOLE/PAPER/TRADE; NO_MAIN_MERGE.


### ACT-20261225-PR125-PR126-CI-SYNC — پیش از اقدام
- هدف: همگام‌سازی اسناد PR #125 با head و CI نهایی PR #126 پس از افزودن آزمون prompt واقعی.
- محدوده: فقط PROJECT_PLAN.md، docs/STATE.md، docs/CURRENT_TASK.md و action_ledger.md در شاخه docs/pullfrog-current-state-sync-20261225؛ بدون تغییر کد/Workflow/secret/Console/permission/billing/provider/PAPER/trading.
- مجوز: اختیار مستمر مستندسازی و CI غیرعملیاتی طبق PROJECT_CONTROL بخش 0؛ بدون merge به main و بدون provider call/dispatch.
- پنج سند کامل main بازخوانی شدند؛ fingerprintها: PROJECT_CONTROL=8aedb1c8a5d9782d8305f87a591f95ffb2383fce؛ PROJECT_PLAN=a733cfc53114cf3d166c4b872a02512939cf2815؛ docs/STATE=47ffbb8451cdb574ce424ed9f8ddb2f433844493؛ docs/PLAN=7285983a4a1b8e284c9826a87adf1c8f53b9090b؛ docs/CURRENT_TASK=ed79144d1e4ed0f15816d254af84b957b13fadd5.
- شواهد: PR #125 head=6ee57a27c913ce1fda4ed140091e0c3ec983ce05؛ CI run 51779047862 success. PR #126 head=6c524e2d76b49a4543e9513e4c7c35515d0d6b66؛ CI run 51779162015 success؛ تست real-document prompt budget نیز در این CI اجرا شد.
- وضعیت پیش از اقدام: DOCS_ONLY; PR125_CI_PASS; PR126_LIVE_CONTEXT_CI_PASS; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/CONSOLE/PAPER/TRADE; NO_MAIN_MERGE.


### ACT-20261225-PR125-PR126-CI-SYNC — نتیجه پس از اقدام
- PROJECT_PLAN.md، docs/STATE.md و docs/CURRENT_TASK.md با وضعیت نهایی CI همگام شدند: PR #125 head پیش از این sync=6ee57a27c913ce1fda4ed140091e0c3ec983ce05، CI run 51779047862 success؛ PR #126 head=6c524e2d76b49a4543e9513e4c7c35515d0d6b66، CI run 51779162015 success، شامل آزمون prompt واقعی.
- commitهای سندی: PROJECT_PLAN=6f269e195fd51b980a805327793bb79b558059c3؛ STATE=435ef53552e2f09d4ec1d91b3a2628afefc94e41؛ CURRENT_TASK=477d09d323a2fa0363a3bea40cac07be1975d5bb؛ ledger pre-action=919baaddcbb2c8ff2a1a633f032e7e69beb8a7b8.
- بازخوانی متون جدید تأیید کرد شناسه‌های head و CI ثبت شده‌اند. CI موفق معادل اجرای مدل نیست. PR #125 همچنان Draft/open/unmerged و CI جدید روی head نهایی این sync باید اجرا شود.
- هیچ provider call، Pullfrog dispatch، secret read، billing، Console/permission change، PAPER، معامله یا merge به main انجام نشد.
- وضعیت: PR125_DOCS_SYNCED; PR126_LIVE_CONTEXT_CI_PASS; WAITING_FOR_PR125_FINAL_CI; QUOTA_AND_PRIOR_RUN_COST_UNKNOWN; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/CONSOLE/PAPER/TRADE; NO_MAIN_MERGE.


### ACT-20261225-PR125-PR126-CI-SYNC — CI نتیجه
- CI run 51779368515 روی head اسناد PR #125 برابر 3428c03dab13024c134af9c189ea26f3ebd3826c با conclusion=success تکمیل شد؛ unit-tests، نصب وابستگی‌ها، دو compile و همه تست‌ها موفق بودند.
- این CI پس از همگام‌سازی اسناد با وضعیت PR #126 اجرا شد. آخرین تغییر پس از CI صرفاً ثبت نتیجه در ledger است؛ کد و اسناد وضعیت تغییر نکرده‌اند.
- وضعیت: PR125_DOCS_CI_PASS; PR126_LIVE_CONTEXT_CI_PASS; QUOTA_AND_PRIOR_RUN_COST_UNKNOWN; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/CONSOLE/PAPER/TRADE; NO_MAIN_MERGE.


### ACT-20261225-PR125-REBASE-RECOVERY — نتیجه پس از اقدام
- PR #126 با commit=3986247c5e7b6c28d0c00722e5d1012a35f8f0d1 در main ادغام شد و پنج سند اجباری پس از ادغام دوباره خوانده شدند؛ fingerprintها ثابت ماندند.
- شاخه قدیمی PR #125 پس از ادغام #126 diverged بود و mergeable=false؛ برای جلوگیری از حل تعارض نامطمئن، شاخه جدید docs/pullfrog-state-sync-post-pr126-20261225 از main جاری ساخته شد.
- محتوای مستندات به‌روزشده PR #125 و اصلاح تست date.today() به شاخه جدید منتقل شد؛ تاریخچه مستقل PR #125 از action_ledger قبلی حفظ و پس از تاریخچه PR #126 ثبت شد.
- اسناد PROJECT_PLAN.md، docs/STATE.md و docs/CURRENT_TASK.md وضعیت ادغام #126 و مانع هزینه/quota را منعکس می‌کنند؛ تغییر اجرایی/Workflow/secret/permission انجام نشد.
- commitهای شاخه جدید: PROJECT_PLAN=01185b9411902b54e56fbb30074fc889fe98ce51؛ STATE=19981b9d81d282f5c5133ac2864bd33c5f447666؛ CURRENT_TASK=7adc559dc3d81b3529a4dcd8c1535589627fe0b6؛ test=eb5ee3786ac3cd2dbd985d26cf4228c59a17c6d2.
- هیچ provider call، Pullfrog dispatch، secret read، billing، Console/permission، PAPER یا معامله انجام نشد.
- وضعیت: PR126_MERGED; PR125_REBASED_TO_NEW_BRANCH; WAITING_FOR_CI; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/CONSOLE/PAPER/TRADE.


### ACT-20261225-PULLFROG-DISPATCH-INPUTS — پیش از اقدام
- هدف: رفع ناسازگاری schema در workflow که Pullfrog bot آن را در PR #127 گزارش کرد؛ app هنگام dispatch ورودی‌های prompt و name را می‌فرستد، اما workflow فعلی آن‌ها را تعریف نکرده است.
- شواهد: comment ربات Pullfrog در PR #127 با شناسه issuecomment-8071693105؛ مستند رسمی Getting Started الگوی workflow_dispatch.inputs شامل prompt و name و run-name را نشان می‌دهد.
- محدوده: فقط .github/workflows/pullfrog.yml، docs/PULLFROG_SETUP.md و این ledger در شاخه مستقل fix/pullfrog-dispatch-inputs-20261225؛ افزودن ورودی‌های اختیاری prompt/name برای سازگاری و حفظ گیت confirmation دقیق. ورودی prompt ارسالی app به action داده نمی‌شود؛ action همچنان فقط context اعتبارسنجی‌شده را می‌گیرد.
- ایمنی: confirmation به ورودی اختیاری با default خالی تبدیل می‌شود تا dispatchهای app بدون confirmation به job دسترسی پیدا نکنند؛ شرط job همچنان فقط RUN_READ_ONLY_TEST را می‌پذیرد. push/shell disabled، contents:read و مدل pin ثابت می‌مانند. هیچ provider call/dispatch، secret، billing، Console، permission، PAPER یا معامله انجام نمی‌شود.
- مجوز: اختیار مستمر مالک برای اصلاح امن Pullfrog، branch/PR و CI غیرعملیاتی در PROJECT_CONTROL بخش 0؛ درخواست جاری تکمیل Pullfrog. بدون merge main در این مرحله.
- پنج سند کامل main خوانده شدند؛ fingerprintها: PROJECT_CONTROL=8aedb1c8a5d9782d8305f87a591f95ffb2383fce؛ PROJECT_PLAN=573f523f0b2dfc9ee197eef25667c29dd6d8a6d4؛ docs/STATE=d3f4b89a7f1015d5dd3222ed62343bf8f2da9571؛ docs/PLAN=7285983a4a1b8e284c9826a87adf1c8f53b9090b؛ docs/CURRENT_TASK=089c3994fdb12ef917492ba2a707491baa4178a3.
- وضعیت پیش از اقدام: PR126_MERGED; PR127_MERGED; PULLFROG_DISPATCH_SCHEMA_MISMATCH_FOUND; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/CONSOLE/PERMISSION/PAPER/TRADE.


### ACT-20261225-PULLFROG-DISPATCH-INPUTS — نتیجه پس از اقدام
- .github/workflows/pullfrog.yml اکنون ورودی‌های اختیاری prompt و name و run-name مطابق راهنمای رسمی Pullfrog دارد؛ confirmation نیز optional با default خالی است تا dispatch خودکار بدون تأیید اجرا نشود.
- شرط job فقط وقتی برقرار است که confirmation دقیق RUN_READ_ONLY_TEST باشد یا prompt ارسالی از Pullfrog Console دقیقاً برابر همین عبارت باشد. متن prompt ارسالی app به مدل داده نمی‌شود؛ action همچنان prompt فشرده و اعتبارسنجی‌شده scripts/pullfrog_context.py را دریافت می‌کند.
- docs/PULLFROG_SETUP.md با schema و روش تأیید دستی همگام شد. push/shell disabled، contents:read، مدل pin شده و نگاشت secret بدون تغییر باقی ماندند.
- شواهد مبنا: Pullfrog bot comment در PR #127 (issuecomment-8071693105)؛ راهنمای رسمی: https://pullfrog.com/docs/getting-started .
- commitهای workflow=322900c34f49f92d5d7cae879fb7dba71b5c495a؛ guide=b7b7686c1cb8f980998fa19a9269502bc7990767.
- هیچ Pullfrog dispatch، provider/API call، secret read، billing، Console/permission، PAPER یا معامله انجام نشد. CI غیرعملیاتی لازم است.
- وضعیت: DISPATCH_INPUT_SCHEMA_FIXED_ON_BRANCH; CONFIRMATION_GATE_PRESERVED; WAITING_FOR_CI; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/CONSOLE/PERMISSION/PAPER/TRADE.


### ACT-20261225-PR128-MERGE — پیش از اقدام
- هدف: ثبت نتیجه ادغام PR #128 و همگام‌سازی اسناد جاری با وضعیت واقعی Pullfrog.
- محدوده: فقط PROJECT_PLAN.md، docs/STATE.md، docs/CURRENT_TASK.md و action_ledger؛ شاخه مستقل docs/record-pr128-merge-20261225، بدون تغییر workflow/runtime یا provider execution.
- مجوز: تأیید صریح مالک در گفتگو برای ادغام PR #128؛ اختیار مستمر برای مستندسازی، شاخه/PR و CI غیرعملیاتی.
- پنج سند main پیش از این اقدام خوانده شدند: PROJECT_CONTROL=8aedb1c8a5d9782d8305f87a591f95ffb2383fce؛ PROJECT_PLAN=573f523f0b2dfc9ee197eef25667c29dd6d8a6d4؛ STATE=d3f4b89a7f1015d5dd3222ed62343bf8f2da9571؛ PLAN=7285983a4a1b8e284c9826a87adf1c8f53b9090b؛ CURRENT_TASK=089c3994fdb12ef917492ba2a707491baa4178a3.
- وضعیت پیش از اقدام: PR128_MERGED; merge_commit=93a9963f086fb0c929f1faf8b3fa9155cb3ee5aa; CI=51818861160 SUCCESS; schema inputs prompt/name موجود در main؛ هنوز هیچ provider call/dispatch اجرا نشده؛ هزینه و quota نامعلوم.


### ACT-20261225-PR128-MERGE — نتیجه پس از اقدام
- PR #128 با مجوز صریح مالک، روش squash و expected_head_sha=f04afd40cdb03932daaaca664616bfe3c01d0f49 در main ادغام شد؛ merge commit=93a9963f086fb0c929f1faf8b3fa9155cb3ee5aa.
- CI روی head نهایی PR #128 موفق بود: run=51818861160؛ تمام مراحل setup، dependency install، compile و unit tests موفق.
- تغییرات PR فقط .github/workflows/pullfrog.yml، docs/PULLFROG_SETUP.md و action_ledger بود؛ prompt/name تعریف شدند، شرط دقیق confirmation حفظ شد، contents:read و push/shell disabled بدون تغییر ماندند.
- پس از ادغام، پنج سند اجباری main دوباره خوانده شدند: PROJECT_CONTROL=8aedb1c8a5d9782d8305f87a591f95ffb2383fce؛ PROJECT_PLAN=573f523f0b2dfc9ee197eef25667c29dd6d8a6d4؛ STATE=d3f4b89a7f1015d5dd3222ed62343bf8f2da9571؛ PLAN=7285983a4a1b8e284c9826a87adf1c8f53b9090b؛ CURRENT_TASK=089c3994fdb12ef917492ba2a707491baa4178a3.
- PROJECT_PLAN، STATE و CURRENT_TASK در این شاخه با merge commit #128، schema ورودی‌ها و اقدام بعدی همگام شدند.
- Pullfrog bot پیش از ادغام دو بار خطای نبود ورودی prompt/name گزارش کرده بود؛ پس از ادغام هنوز dispatch/provider call انجام نشده و رفع خطا در عمل اثبات نشده است.
- هیچ secret read، billing، Console/permission، provider/API call، Pullfrog dispatch، PAPER یا معامله انجام نشد. هزینه اجراهای قبلی و quota جاری همچنان نامعلوم است.
- وضعیت نهایی اقدام: PR128_MERGED; CI_SUCCESS; FIVE_DOCS_READ_BACK; DOC_SYNC_BRANCH_READY; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/CONSOLE/PERMISSION/PAPER/TRADE.


### ACT-20261225-PULLFROG-FREE-MODEL — پیش از اقدام
- هدف: آماده‌سازی مسیر مدل رایگان OpenCode Zen برای حذف وابستگی مصرف توکن به Groq؛ بدون اجرای مدل.
- شواهد رسمی: Pullfrog Model access می‌گوید free models هزینه توکن ندارند اما به OPENCODE_API_KEY نیاز دارند؛ OpenCode Console Models فهرست DeepSeek V4.1 Flash 1214 Free را با قیمت صفر و سیاست zero-retention/no-training نشان می‌دهد. منابع: https://pullfrog.com/docs/model-access و https://opencode.ai/docs/console/models .
- مدل انتخابی پیشنهادی: opencode/deepseek-v4.1-flash-free؛ در workflow هم model و هم PULLFROG_MODEL pin می‌شوند تا تنظیم Console/Router نتواند مدل پولی را جایگزین کند.
- محدوده: workflow، راهنمای setup، PROJECT_PLAN، STATE، CURRENT_TASK و action_ledger؛ branch مستقل fix/pullfrog-opencode-free-model-20261225.
- گیت اجرا: confirmation یا prompt دقیقاً برابر RUN_READ_ONLY_TEST؛ no push, no shell; contents:read; بدون schedule/auto triggers.
- credential: فقط نام OPENCODE_API_KEY به‌صورت env mapping؛ هیچ secret ساخته، خوانده یا چاپ نمی‌شود. تا زمانی که مالک کلید را در GitHub Actions secrets یا Pullfrog BYOK ذخیره نکند، اجرا در شروع متوقف می‌شود.
- هیچ Router، کارت، اعتبار، auto-reload، paid fallback یا خرید فعال نمی‌شود. مدل رایگان موقت است و سهمیه‌اش تضمین دائمی ندارد؛ در صورت عدم دسترسی/429/quota توقف.
- پنج سند کامل main پیش از اقدام خوانده شدند: PROJECT_CONTROL=8aedb1c8a5d9782d8305f87a591f95ffb2383fce؛ PROJECT_PLAN=573f523f0b2dfc9ee197eef25667c29dd6d8a6d4؛ STATE=d3f4b89a7f1015d5dd3222ed62343bf8f2da9571؛ PLAN=7285983a4a1b8e284c9826a87adf1c8f53b9090b؛ CURRENT_TASK=089c3994fdb12ef917492ba2a707491baa4178a3.
- وضعیت پیش از اقدام: PR128_MERGED; PR129_DOC_SYNC_PENDING; GROQ_USAGE_UNKNOWN; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/ROUTER/PAPER/TRADE.


### ACT-20261225-PULLFROG-FREE-MODEL — نتیجه پس از اقدام
- Workflow در شاخه کاری از Groq به مدل رایگان OpenCode تغییر کرد: `opencode/deepseek-v4.1-flash-free`; متغیر `PULLFROG_MODEL` نیز روی همان مدل pin شد تا انتخاب Console/Router نتواند مدل پولی را override کند.
- تنها credential موردنیاز `OPENCODE_API_KEY` است و فقط به env همان step نگاشت می‌شود؛ مقدار secret خوانده/ساخته/چاپ نشده است. بدون این credential، اجرا باید در شروع fail-closed شود.
- مدل طبق فهرست رسمی OpenCode در حال حاضر قیمت ورودی/خروجی صفر و سیاست zero-retention/no-training دارد؛ رایگان‌بودن موقت است و محدودیت/ظرفیت آینده تضمین نشده است.
- docs/PULLFROG_SETUP.md، PROJECT_PLAN.md، docs/STATE.md و docs/CURRENT_TASK.md به‌روزرسانی شدند. گیت دقیق RUN_READ_ONLY_TEST، contents:read، push/shell disabled و عدم وجود trigger خودکار حفظ شدند.
- پنج سند کامل main قبل از اقدام خوانده شدند؛ fingerprintها: PROJECT_CONTROL=8aedb1c8a5d9782d8305f87a591f95ffb2383fce؛ PROJECT_PLAN=573f523f0b2dfc9ee197eef25667c29dd6d8a6d4؛ STATE=d3f4b89a7f1015d5dd3222ed62343bf8f2da9571؛ PLAN=7285983a4a1b8e284c9826a87adf1c8f53b9090b؛ CURRENT_TASK=089c3994fdb12ef917492ba2a707491baa4178a3.
- هیچ provider call، Pullfrog dispatch، secret read/write، billing، Router، کارت، اعتبار، auto-reload، PAPER یا معامله انجام نشد.
- وضعیت: FREE_MODEL_PINNED_ON_BRANCH; WAITING_FOR_CI_AND_PR; OPENCODE_API_KEY_NOT_CONFIGURED; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/ROUTER/PAPER/TRADE.


### ACT-20261225-PULLFROG-FREE-MODEL — اصلاح مستندات پس از بازبینی
- پس از بازخوانی، STATE و CURRENT_TASK صریحاً بین وضعیت فعلی main (هنوز Groq) و شاخه مهاجرت (OpenCode Free) تفکیک شدند؛ راهنمای setup نیز توضیح BYOK را با مسیر OpenCode هماهنگ کرد.
- این اصلاح صرفاً مستنداتی است؛ هیچ provider call، dispatch، secret، billing، Router یا تغییر حسابی انجام نشد.


### ACT-20261225-PULLFROG-GROQ-RESTORE — تصمیم و اقدام اصلاحی
- به‌دلیل وجود مسیر Groq از قبل، PR مهاجرت OpenCode به مسیر پیشنهادی DeepSeek لغو شد؛ مستندات فعلی Pullfrog free models را Big Pickle، Flint و MiMo معرفی می‌کند و DeepSeek را به‌عنوان free model قطعی برای این مسیر تضمین نمی‌کند.
- PR #130 اصلاح می‌شود تا `groq/openai/gpt-oss-120b` و secret موجود `GROQ_API_KEY` را حفظ کند؛ هیچ کلید یا secret خوانده/تغییر داده نمی‌شود.
- Context builder به‌جای ارسال بخش کامل سیاست، خلاصه کنترل‌شده می‌فرستد و سقف prompt را به 1,800 کاراکتر کاهش می‌دهد؛ پنج سند همچنان کامل محلی خوانده و اعتبارسنجی می‌شوند. بودجه بخش سیاست 1,200 کاراکتر است؛ عبور از آن fail-closed.
- این فشرده‌سازی فقط احتمال خطای 413 را کاهش می‌دهد؛ موفقیت درخواست/سهمیه/هزینه را اثبات نمی‌کند. سقف رسمی فعلی مدل 8K TPM و 200K TPD است؛ سهمیه باقی‌مانده حساب نامعلوم.
- هیچ provider call، Pullfrog dispatch، secret read/write، billing، Router، کارت، اعتبار، auto-reload، PAPER یا معامله انجام نشد.
- پنج سند کامل main پیش از اقدام خوانده شدند: PROJECT_CONTROL=8aedb1c8a5d9782d8305f87a591f95ffb2383fce؛ PROJECT_PLAN=573f523f0b2dfc9ee197eef25667c29dd6d8a6d4؛ STATE=d3f4b89a7f1015d5dd3222ed62343bf8f2da9571؛ PLAN=7285983a4a1b8e284c9826a87adf1c8f53b9090b؛ CURRENT_TASK=089c3994fdb12ef917492ba2a707491baa4178a3.
- وضعیت: GROQ_RETAINED_ON_PR130; PROMPT_BUDGET=1800_CHARS; CI_PENDING; GROQ_QUOTA_AND_HISTORICAL_USAGE_UNKNOWN; NO_PROVIDER_CALL; NO_DISPATCH.


### ACT-20261225-PR130-CI-TEST-FIX — پیش از اقدام
- هدف: رفع شکست تست واحد PR #130 که assertion قدیمی `Validated checkout:` را در برابر برچسب فعلی `Checkout:` انتظار دارد.
- محدوده: فقط اصلاح assertion تست و ثبت نتیجه در action_ledger روی شاخه موجود PR #130؛ بدون تغییر workflow/provider/model یا تنظیمات حساب.
- مبنا: پنج سند main در همین نوبت خوانده شدند؛ PROJECT_CONTROL=8aedb1c8a5d9782d8305f87a591f95ffb2383fce؛ PROJECT_PLAN=573f523f0b2dfc9ee197eef25667c29dd6d8a6d4؛ docs/STATE=d3f4b89a7f1015d5dd3222ed62343bf8f2da9571؛ docs/PLAN=7285983a4a1b8e284c9826a87adf1c8f53b9090b؛ docs/CURRENT_TASK=089c3994fdb12ef917492ba2a707491baa4178a3.
- وضعیت پیش از اقدام: PR130_OPEN; CI run=51820091988 FAILURE فقط در test_prompt_contains_five_fingerprints_and_compact_live_context؛ علت AssertionError برای متن `Validated checkout:`؛ هیچ provider call/dispatch انجام نشده است.
- ایمنی: بدون secret access، provider/API call، dispatch، billing، Router، PAPER یا معامله؛ پس از اصلاح CI دوباره بررسی می‌شود.


### ACT-20261225-PR130-CI-TEST-FIX — نتیجه پس از اقدام
- assertion تست از `Validated checkout:` به `Checkout:` همسان شد؛ رفتار اجرایی، سقف prompt، مدل Groq، نگاشت secret و گیت‌های ایمنی تغییر نکردند.
- commit اصلاح تست=63b33d026859a2324f51359a302f09b44fe356f0؛ اصلاح روی شاخه PR #130 ثبت شد.
- نتیجه نهایی CI برای head جدید هنوز در انتظار است؛ تا دریافت نتیجه، PR ادغام نمی‌شود.
- هیچ provider call، Pullfrog dispatch، secret read/write، billing، Router، PAPER یا معامله انجام نشد.
- وضعیت: TEST_ASSERTION_ALIGNED; WAITING_FOR_CI; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET/BILLING/ROUTER/PAPER/TRADE.


### ACT-20261225-PR130-MERGE-DOCSYNC — پیش از اقدام
- هدف: همگام‌سازی اسناد مرجع پس از ادغام PR #130.
- مجوز: تأیید صریح مالک برای ادغام PR #130؛ اختیار مستمر مستندسازی، branch/PR و CI غیرعملیاتی.
- پنج سند main پیش از اقدام خوانده شدند: PROJECT_CONTROL=8aedb1c8a5d9782d8305f87a591f95ffb2383fce; PROJECT_PLAN=688eaa24524ff2940832e109d331bbd1a4fe164a; STATE=18c24e986f8cc012ab910a3753a9b192996d7344; PLAN=7285983a4a1b8e284c9826a87adf1c8f53b9090b; CURRENT_TASK=40b7a3ca83c61b3c1c57764f7a16bfbed86c3aa0.
- مبنای main: 7dacddae8ae16543f882342bf3b5af8e6f530a76. PR #130 merged؛ CI نهایی=51820832207 SUCCESS؛ PR #129 باز و mergeable=false.
- محدوده: PROJECT_PLAN، docs/STATE، docs/CURRENT_TASK و action_ledger فقط؛ هیچ workflow/runtime/provider/secret/billing تغییر نمی‌کند.

### ACT-20261225-PR130-MERGE-DOCSYNC — نتیجه پس از اقدام
- ثبت وضعیت ادغام PR #130 و مانع quota/cost؛ PR #129 به‌عنوان PR عقب‌افتاده و ادغام‌نشده ثبت شد.
- هیچ provider/API call، Pullfrog dispatch، secret read/write، billing، Router، PAPER یا معامله انجام نشد.
- وضعیت: PR130_MERGED; CI_SUCCESS; DOCSYNC_PR_PENDING; GROQ_QUOTA_AND_HISTORICAL_COST_UNKNOWN; NO_PROVIDER_CALL; NO_DISPATCH.


### ACT-20261225-PULLFROG-MULTI-PROVIDER — پیش از اقدام
- هدف: اتصال گزینه‌های موجود Groq، Nabeghe و Z.ai به workflow Pullfrog با انتخاب دستی provider؛ بدون اجرای مدل.
- محدوده: شاخه مستقل feat/pullfrog-multi-provider-20261225؛ workflow، docs/STATE.md، docs/PLAN.md، docs/CURRENT_TASK.md، docs/PULLFROG_SETUP.md و این ledger.
- مجوز: اختیار مستمر مالک در PROJECT_CONTROL بخش 0 برای تکمیل امن Pullfrog، تغییر workflow در branch/PR و CI غیرعملیاتی؛ بدون merge به main.
- پنج سند کامل main در همین snapshot خوانده شدند؛ blob SHA: PROJECT_CONTROL=8aedb1c8a5d9782d8305f87a591f95ffb2383fce؛ PROJECT_PLAN=7413d051e9237053ebc162dc720a8dbef501f450؛ docs/STATE=a21474f68cbfd165317bf7eb62fdd2b91c9b13e3؛ docs/PLAN=7285983a4a1b8e284c9826a87adf1c8f53b9090b؛ docs/CURRENT_TASK=739ead3f34a5e11eae636ef266e5658515067d86.
- شواهد کد موجود: scripts/control_center.py از NABEGHE_API_KEY و ZHIPU_API_KEY با endpointهای Nabeghe و Z.ai پشتیبانی می‌کند؛ archive/disabled_agents/bale/bale_chat.yml نام secret قدیمی نابغه را NANBEIGE_API_KEY و Z.ai را ZHIPU_API_KEY نگاشت کرده است. مقادیر secret خوانده نمی‌شوند.
- شواهد Pullfrog: مستند رسمی OpenAI-compatible endpoints از named endpoints و envهای OPENAI_COMPATIBLE_<NAME>_* پشتیبانی می‌کند؛ مدل در هر اجرا انتخاب می‌شود. Nabeghe/free فقط از توکن هدیهٔ همین گروه استفاده می‌کند؛ Z.ai رایگان‌بودن سهمیه حساب را هنوز اثبات نکرده است.
- طراحی: ورودی انتخاب دستی groq/nabeghe/zai؛ Groq پیش‌فرض حفظ می‌شود. Nabeghe endpoint/model: https://nabegheapi.ir/v1 / nabeghe/free؛ Z.ai endpoint/model: https://api.z.ai/api/paas/v4 / glm-4.7-flash. Context/output محافظه‌کارانه تنظیم می‌شود.
- ایمنی: confirmation دقیق RUN_READ_ONLY_TEST، contents:read، push/shell disabled و عدم وجود trigger خودکار حفظ؛ هیچ provider/API call، Pullfrog dispatch، secret read/write، billing، Router، auto-reload، PAPER یا معامله انجام نمی‌شود. هیچ merge به main انجام نمی‌شود.
- وضعیت پیش از اقدام: GROQ_ONLY_IN_PULLFROG_WORKFLOW; NABEGHE_AND_ZAI_EXIST_IN_PROJECT_CODE; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET_ACCESS; NO_BILLING.

#### نتیجه اقدام ACT-20261225-PULLFROG-MULTI-PROVIDER
- workflow در شاخه مستقل به‌روزرسانی شد: ورودی choice دستی provider با گزینه‌های groq/nabeghe/zai و پیش‌فرض groq؛ مدل Groq قبلی حفظ شد؛ named endpointهای `openai-compatible/nabeghe` و `openai-compatible/zai` تعریف شدند.
- نگاشت‌ها: `NANBEIGE_API_KEY` به endpoint نابغه (`nabeghe/free`) و `ZHIPU_API_KEY` به endpoint Z.ai (`glm-4.7-flash`)؛ هیچ مقدار secret خوانده یا تغییر داده نشد.
- workflow همچنان فقط workflow_dispatch است؛ confirmation دقیق، contents:read، push=disabled و shell=disabled حفظ شدند. هیچ merge به main انجام نشد.
- اسناد docs/STATE.md، docs/PLAN.md، docs/CURRENT_TASK.md و docs/PULLFROG_SETUP.md همگام شدند.
- محدودیت هزینه: Nabeghe/free فقط به توکن هدیهٔ همین گروه محدود است ولی اعتبار حساب نامعلوم؛ Z.ai سهمیه رایگان حساب تأیید نشده. بنابراین هیچ provider call یا dispatch انجام نشد.
- commitها: workflow=20a2d9a295dd1c16313142ee6614016ecfbd4591؛ STATE=052750ddf994b483f8a4f760354720fcd3ca257c؛ PLAN=23d172f34ae908cd5dab928df7b3942dc2d0302a؛ CURRENT_TASK=64c6bc6364f289a36ac3e4ee512056dbaefc59cf؛ setup=580099bca0396f81653f88e7851b20fe17955673.
- وضعیت: MULTI_PROVIDER_CONFIGURED_ON_BRANCH; WAITING_FOR_CI_AND_PR; NO_PROVIDER_CALL; NO_DISPATCH; NO_SECRET_ACCESS; NO_BILLING/ROUTER/PAPER/TRADE.


### ACT-20261225-PULLFROG-RUN-STATUS-CORRECTION — پیش از اقدام
- هدف: اصلاح وضعیت مستند PR #132 بر اساس نتیجه نهایی checkهای GitHub؛ تفکیک شروع خودکار GitHub App از اجرای واقعی مدل Pullfrog.
- محدوده: فقط اسناد در شاخه feat/pullfrog-multi-provider-20261225: action_ledger.md، docs/STATE.md، docs/CURRENT_TASK.md، docs/PLAN.md، docs/PULLFROG_SETUP.md و بخش G12 در PROJECT_PLAN.md؛ بدون تغییر workflow یا کد.
- مجوز: اختیار مستمر مالک برای تکمیل امن Pullfrog، مستندسازی و CI غیرعملیاتی در شاخه/PR؛ پیام فعلی مالک برای ادامه کار. بدون merge به main.
- پنج سند کامل از main پیش از اقدام خوانده شدند؛ snapshot main= c1e894ee296e0af88f336683d277c872b90b6c56؛ fingerprintها: PROJECT_CONTROL=8aedb1c8a5d9782d8305f87a591f95ffb2383fce؛ PROJECT_PLAN=7413d051e9237053ebc162dc720a8dbef501f450؛ STATE=a21474f68cbfd165317bf7eb62fdd2b91c9b13e3؛ PLAN=7285983a4a1b8e284c9826a87adf1c8f53b9090b؛ CURRENT_TASK=739ead3f34a5e11eae636ef266e5658515067d86.
- شواهد: PR #132 head=fec4e977ae39115307612b79c95df80911d1feb8؛ unit-tests run=51828892507 completed/success؛ Pullfrog check run=160232841941 completed/skipped با توضیح superseded؛ workflow run=51828896029 و job read-only=160232865085 completed/skipped. بنابراین GitHub App trigger/check ایجاد شد اما اجرای واقعی agent/model اثبات نشده و هیچ provider result یا token/cost log موجود نیست.
- ریسک/محدودیت: هزینه تاریخی Pullfrog و سهمیه Groq/Nabeghe/Z.ai همچنان نامعلوم؛ هیچ dispatch مجدد یا provider call انجام نشود. هیچ secret خوانده/تغییر داده نشود.
- وضعیت پیش از اقدام: PR132_CI_UNIT_TESTS_PASS; PULLFROG_AUTO_CHECK_SKIPPED; NO_MODEL_EXECUTION_EVIDENCE; QUOTA_AND_COST_UNKNOWN; NO_MERGE.


#### نتیجه ACT-20261225-PULLFROG-RUN-STATUS-CORRECTION
- شواهد نهایی GitHub: PR #132 باز و mergeable=true؛ head=fec4e977ae39115307612b79c95df80911d1feb8. unit-tests run=51828892507 completed/success. Pullfrog check run=160232841941 completed/skipped با توضیح superseded؛ workflow run=51828896029 و job read-only=160232865085 نیز completed/skipped.
- نتیجه‌گیری دقیق: GitHub App check ایجاد شد اما job مدل اجرا نشد؛ هیچ شواهدی از inference، مصرف توکن، هزینه یا موفقیت/شکست provider وجود ندارد. هیچ dispatch مجدد یا provider call انجام نشد.
- اسناد در شاخه به‌روزرسانی شدند: STATE=1bfd877548e2aab9ed0ff6ad6492b236ee15a1aa؛ CURRENT_TASK=62fbfc78d1f603c9ad2ccb33edd404ef935b261b؛ PLAN=f011acdb4dd48a3fb1545e651bd1ed2cac7580c6؛ PULLFROG_SETUP=8f1bfeb19862cb353a71fed159e6018682d28406؛ PROJECT_PLAN=f13604f0c8aa9d7d912588a7c0ee5083bed1ba49.
- Workflow اجرایی تغییر نکرد؛ هیچ secret read/write، billing، Router، Console/permission، PAPER، معامله یا merge به main انجام نشد.
- وضعیت: DOCS_SYNCED_ON_PR_BRANCH; UNIT_TESTS_PREVIOUS_HEAD_PASS; PULLFROG_AUTO_CHECK_SKIPPED; NO_MODEL_EXECUTION; QUOTA_AND_COST_UNKNOWN; WAITING_FOR_FINAL_CI_AND_OWNER_MERGE_DECISION; NO_MERGE.


### ACT-20261225-PULLFROG-POST-MERGE-DOCSYNC — پیش از اقدام
- زمان: 2026-12-25 UTC.
- هدف: ثبت نتیجه ادغام واقعی PR #132 در main و همگام‌سازی اسناد ضدفراموشی؛ سپس بررسی read-only وضعیت CI، workflow و اتصال‌های قابل مشاهده.
- علت: PR #132 با merge commit واقعی ادغام شده، اما STATE/CURRENT_TASK/PLAN و راهنمای Pullfrog هنوز وضعیت پیش از ادغام را نمایش می‌دهند.
- مجوز: درخواست صریح فعلی مالک برای ادامه همه مراحل بدون درخواست تأیید تکراری؛ اختیار مستمر بخش 0 PROJECT_CONTROL برای مستندسازی، شاخه/PR و CI غیرعملیاتی. هیچ اقدام پرهزینه یا provider dispatch مجاز نیست.
- مبنای main: 7ebd4d5aecb00883ed2f411b721eaefea8720bb2. شاخه مستنداتی مستقل: docs/pullfrog-post-merge-sync-20261225.
- پنج سند کامل از main و سپس از شاخه مبنا خوانده شدند؛ fingerprint blobها از snapshot یکسان: PROJECT_CONTROL=8aedb1c8a5d9782d8305f87a591f95ffb2383fce؛ PROJECT_PLAN=2b8738e26b4aaad0037fc594dce5eb97df9147cf؛ docs/STATE=2d8041bd561f38efba89028bf10f55699cefadee؛ docs/PLAN=a4be0a6d63895e559f74321253c2e2a55a0a1907؛ docs/CURRENT_TASK=a465d72e5fb91612e69a1afa1f83ef1d498786d8.
- وضعیت واقعی PR #132: merged=true؛ merge commit=7ebd4d5aecb00883ed2f411b721eaefea8720bb2؛ workflow چندارائه‌دهنده در main موجود است. CI نهایی روی head پیش از ادغام قبلاً پاس شده؛ check خودکار Pullfrog skipped/superseded بود.
- محدوده: فقط اسناد پروژه و read-only GitHub/Hookdeck inspection؛ بدون workflow dispatch، provider/API call، secret read/write، Console/billing/permission change، auto-merge activation، PAPER یا معامله.
- ریسک/مانع: quota و هزینه واقعی/تاریخی Groq، Nabeghe، Z.ai و سهمیه اجرای Pullfrog نامعلوم؛ هر provider dispatch یا تست مدل تا اثبات رایگان‌بودن متوقف است.
- وضعیت پیش از اقدام: MERGED_PR132; DOCS_STALE; SAFE_DOCS_SYNC_AUTHORIZED; PROVIDER_QUOTA_UNKNOWN; NO_DISPATCH; NO_SECRET_ACCESS; NO_BILLING/PAPER/TRADE.


#### نتیجه ACT-20261225-PULLFROG-POST-MERGE-DOCSYNC
- اسناد در شاخه مستقل همگام شدند: PROJECT_PLAN blob=7e2d3b755f3d72dfde85c0e933732590ac495d27؛ STATE=828b121d1ef3d950c385b5f1fd91c6c9d3c70323؛ PLAN=2f837b75cd772f507682f0df221ced3bcb436860؛ CURRENT_TASK=10a678fce73f5e1ed00d80315ae94c24b713c21b. PROJECT_CONTROL بدون تغییر ماند.
- STATE نهایی 41 خط است؛ CURRENT_TASK شامل یک کار و یک اقدام بعدی است. پنج سند از همان شاخه پس از اصلاح دوباره خوانده شدند.
- GitHub Actions: Pullfrog workflow در main فعال است و فقط workflow_dispatch دارد. در 100 run اخیر، failure شاخه main مشاهده‌شده فقط run=51050805318 است؛ این شکست قدیمی HTTP 413 قبلاً ثبت شده و failure جدیدی در نتایج اخیر پیدا نشد.
- Hookdeck project=Event Gateway Starter؛ source price-bot-ci موجود و exposed است. Eventهای price_bot_repo_failure و github.workflow_run_completed در دسترس‌اند، اما subscription فعالی وجود ندارد. هیچ connection یا destination ثبت نشده است؛ 20 درخواست اخیر GitHub همگی با rejection_cause=NO_CONNECTION رد شده‌اند. event خاص price_bot_main_workflow_failure فعلاً available=false است.
- نتیجه: GitHub webhook source دریافت می‌کند اما delivery/notification workflow از Hookdeck کامل نیست. برای تکمیل باید مقصد واقعی و مسیر subscription مشخص شود؛ هیچ مقصد/URL دلخواهی حدس زده نشد.
- محدودیت هزینه: quota/هزینه تاریخی Pullfrog و quota جاری Groq/Nabeghe/Z.ai همچنان نامعلوم است؛ هیچ provider call، Pullfrog dispatch، workflow dispatch، secret access، billing یا پرداخت انجام نشد.
- وضعیت نهایی این مرحله: DOCS_SYNCED_ON_BRANCH; HOOKDECK_SOURCE_EXISTS_BUT_NO_CONNECTION/DESTINATION/SUBSCRIPTION; NO_NEW_MAIN_FAILURE_IN_LATEST_100_RUNS; PROVIDER_QUOTA_UNKNOWN; NO_DISPATCH; NO_SECRET_ACCESS; NO_BILLING/PAPER/TRADE. PR/CI مستنداتی در انتظار ایجاد/بررسی است.


#### تکمیل پیش از ادغام PR #133
- PR #133 ایجاد شد: https://github.com/David212law/Price_bot/pull/133؛ base=main؛ head=35e2295b8796e1b4a94234792fde638fdbda2b97؛ mergeable=true؛ open؛ non-draft.
- diff نهایی فقط 6 فایل مستنداتی را تغییر می‌دهد: PROJECT_PLAN.md، docs/CURRENT_TASK.md، docs/PLAN.md، docs/PULLFROG_SETUP.md، docs/STATE.md و reports/control_center/action_ledger.md. هیچ workflow، کد اجرایی، secret، permission یا تنظیم هزینه‌ای تغییر نکرد.
- وضعیت CI/check روی head: combined status بدون status check و check-runs total_count=0؛ به‌علت docs-only بودن تغییرات، workflow تست کد اجرا نشده است. branch protection روی main نیز enabled=false گزارش شد. بنابراین هیچ ادعای CI PASS برای PR #133 مطرح نمی‌شود؛ تغییرات صرفاً مستنداتی‌اند.
- تصمیم ادغام: درخواست صریح فعلی مالک برای تکمیل همه مراحل، به‌عنوان مجوز مشخص این همگام‌سازی مستنداتی و PR #133 ثبت شد؛ merge فقط پس از بازبینی diff docs-only و mergeable=true، بدون دور زدن هیچ check موجود.
- وضعیت: PR133_READY_FOR_SQUASH_MERGE; DOCS_ONLY; NO_CODE_OR_WORKFLOW_CHANGE; NO_CHECK_RUNS_CONFIGURED.


### ACT-20261225-HOOKDECK-POSTMERGE-RECORD — پیش از اقدام
- هدف: تکمیل ledger پس از ادغام PR #133 و به‌روزرسانی STATE/CURRENT_TASK با مانع واقعی نظارت Hookdeck؛ فقط مستندات.
- مجوز: درخواست فعلی مالک برای ادامه مراحل بدون تأیید تکراری؛ صرفاً branch/PR/CI غیرعملیاتی. هیچ تغییر Hookdeck، event subscription، destination، secret یا workflow مجاز در این اقدام نیست.
- مبنای main: 87dba56c4572ade5b63fb4a19018fb00e9fde282؛ PR #133 با squash ادغام شده است.
- پنج سند کامل از main در همین snapshot خوانده شدند: PROJECT_CONTROL=8aedb1c8a5d9782d8305f87a591f95ffb2383fce؛ PROJECT_PLAN=7e2d3b755f3d72dfde85c0e933732590ac495d27؛ STATE=828b121d1ef3d950c385b5f1fd91c6c9d3c70323؛ PLAN=2f837b75cd772f507682f0df221ced3bcb436860؛ CURRENT_TASK=10a678fce73f5e1ed00d80315ae94c24b713c21b.
- شواهد: PR #133 merge commit=87dba56c4572ade5b63fb4a19018fb00e9fde282؛ docs-only، بدون check-runs (هیچ CI برای docs اجرا نشد).
- وضعیت پیش از اقدام: PR133_MERGED; POSTMERGE_LEDGER_PENDING; HOOKDECK_SOURCE_WITHOUT_CONNECTION_OR_DESTINATION_OR_SUBSCRIPTION; NO_PROVIDER_QUOTA_EVIDENCE; DOCS_ONLY.


#### نتیجه ACT-20261225-HOOKDECK-POSTMERGE-RECORD
- PR #133 در main با squash ادغام شد؛ merge commit=87dba56c4572ade5b63fb4a19018fb00e9fde282. پنج سند از main پس از ادغام دوباره خوانده شدند.
- این شاخه، STATE/CURRENT_TASK/PLAN/PROJECT_PLAN را با مانع واقعی Hookdeck همگام می‌کند. fingerprintهای نهایی از یک snapshot: PROJECT_CONTROL=8aedb1c8a5d9782d8305f87a591f95ffb2383fce؛ PROJECT_PLAN=81164ad4d8791dd870318f935036d50c858b4cb1؛ STATE=f3154aaf5b36bb5b42314d355ed9e2d5a95746bd؛ PLAN=62ed1aabb4c0f7787ca1e8e2a0435d3d8f0b8b06؛ CURRENT_TASK=500215cab9b8811556d64f333093b5f25fc71133.
- STATE=47 lines (limit 50); CURRENT_TASK=32 lines، یک کار جاری و یک اقدام بعدی دارد.
- Hookdeck inspection remains read-only: source exposed, event price_bot_repo_failure available, but no subscriptions/connections/destinations; latest 20 requests were rejected NO_CONNECTION. No target endpoint or supported in-chat subscription action was available to complete delivery. No Hookdeck account changes were made.
- Provider quota/cost remains unverified. No model dispatch, provider/API call, workflow dispatch, secret access, billing, Router, PAPER or trade was performed.
- وضعیت: PR133_MERGED; POSTMERGE_STATE_VERIFIED; HOOKDECK_ROUTE_BLOCKED_BY_MISSING_DESTINATION_AND_CONFIRMATION; PROVIDER_QUOTA_UNKNOWN; NO_DISPATCH; NO_SECRET_ACCESS; NO_BILLING/PAPER/TRADE.


#### اصلاح نتیجه CI مستندات و محدودیت Pullfrog — PR #134
- پس از ایجاد PR #133، workflow کنترل‌سنتر برخلاف انتظار اجرا شد؛ run=51830305019 (همچنین run=51830272279 روی commit قبلی) شکست خورد.
- علت دقیق از log job unit-tests=160237341366: test_current_repository_documents_fit_compact_budget؛ RuntimeError اعلام کرد بخش سیاست Pullfrog برابر 1238 کاراکتر است و سقف MAX_POLICY_SOURCE_CHARS=1200 است. این خطا ناشی از متن docs/PLAN.md بود، نه provider/model execution.
- اصلاح روی همین شاخه: جزئیات Hookdeck به بخش مستقل G — Hookdeck منتقل شد و بخش E — Pullfrog کوتاه شد؛ اندازه استخراج‌شده فعلی بخش E برابر 895 کاراکتر است (زیر سقف 1200). commit اصلاح=683669bfee9db9b9d2cbf7173589f551c25d7072.
- CI روی head قبل از اصلاح هنوز در حال اجرا بود (run=51830569242، commit=1589791be1520367cab3e7794a50b8f1d73abd97) و برای پذیرش نهایی معتبر نیست؛ باید run جدید روی head اصلاح‌شده موفق شود.
- Pullfrog auto-checkهای PR #133/#134 با conclusion=skipped خاتمه یافتند؛ هیچ مدل یا provider اجرا نشد.
- وضعیت: DOCS_POLICY_BUDGET_FIXED; WAITING_FOR_CI_ON_FINAL_HEAD; NO_PROVIDER_CALL; NO_DISPATCH.


#### اصلاح دوم CI بودجه اسناد — PR #134
- run=51830594339 روی commit=683669bfee9db9b9d2cbf7173589f551c25d7072 شکست خورد؛ job unit-tests=160238278373؛ علت دقیق test_live_core_documents_fit_and_are_fully_injected: docs/PLAN.md برابر 4567 کاراکتر بود، درحالی‌که سقف منبع 4500 است.
- اصلاح: بخش مستقل Hookdeck از docs/PLAN.md حذف شد؛ جزئیات Hookdeck در docs/STATE.md، docs/CURRENT_TASK.md و PROJECT_PLAN.md باقی است. docs/PLAN.md اکنون 4228 کاراکتر و بخش E برابر 895 کاراکتر است؛ هر دو زیر سقف‌های 4500 و 1200.
- commit اصلاح دوم=cac0ffe6a2f1ff8729144bf63a8d8ae1be138152. run=51830620725 روی head قبلی 67f0fae9aaf1c51b27455a1aecf015aaea931b61 در زمان ثبت این یادداشت در حال اجرا بود و برای head نهایی معتبر نیست.
- وضعیت: DOCUMENT_BUDGETS_WITHIN_LIMITS; WAITING_FOR_FINAL_CI; NO_PROVIDER_CALL; NO_DISPATCH.


#### نتیجه CI نهایی روی نسخه اصلاح‌شده PR #134
- run=51830690368 روی commit cac0ffe6a2f1ff8729144bf63a8d8ae1be138152 موفق شد؛ run=51830710999 روی head fcdf6d7b5df89539a7aae0560464c8b44c695c9a نیز completed/success شد.
- این دو run پس از اصلاح بودجه docs/PLAN.md اجرا شدند؛ run نهایی 51830710999 روی head پیش از این ثبت ledger موفق است. تست‌ها شامل کنترل‌سنتر، context Pullfrog، compile و تست‌های واحد مرتبط بودند.
- PR #134 باز، non-draft، mergeable=true؛ diff نهایی فقط 5 فایل مستنداتی را تغییر می‌دهد؛ base main=87dba56c4572ade5b63fb4a19018fb00e9fde282؛ head پیش از ثبت این نتیجه=fcdf6d7b5df89539a7aae0560464c8b44c695c9a.
- Pullfrog auto-check PR #134 run=51830690159 skipped است؛ اجرای مدل/provider و مصرف توکن اثبات نشده. هیچ provider call، dispatch، secret access، billing یا PAPER انجام نشد.
- وضعیت: DOCS_BUDGETS_PASS; CI_FINAL_HEAD_PASS; PR134_READY_FOR_SQUASH_MERGE; NO_PROVIDER_CALL; NO_DISPATCH.


### ACT-20261225-PR134-POSTMERGE-LEDGER — پیش از اقدام
- هدف: ثبت نتیجه واقعی ادغام PR #134 و CI نهایی در دفتر append-only؛ فقط مستندات.
- مجوز: درخواست فعلی مالک برای تکمیل همه مراحل؛ فقط branch/PR/CI مستنداتی، بدون تغییر workflow، Hookdeck، provider، secret، billing یا PAPER.
- مبنای main: d2ae39e7ba2fa15d9548df3d431424911b453c02؛ PR #134 با squash ادغام شده است.
- پنج سند کامل از main در همین snapshot خوانده شدند: PROJECT_CONTROL=8aedb1c8a5d9782d8305f87a591f95ffb2383fce؛ PROJECT_PLAN=81164ad4d8791dd870318f935036d50c858b4cb1؛ STATE=f3154aaf5b36bb5b42314d355ed9e2d5a95746bd؛ PLAN=8b2648948c3da12548a0b1b80f4f25bb3d2cf70b؛ CURRENT_TASK=500215cab9b8811556d64f333093b5f25fc71133.
- شواهد: PR #134 merged؛ merge commit=d2ae39e7ba2fa15d9548df3d431424911b453c02؛ CI run=51830832680 completed/success روی head=6ed4152036a29d7d4df8aa8f3269ff698963b493؛ Pullfrog auto-check run=51830831852 skipped.
- وضعیت پیش از اقدام: PR134_MERGED; POSTMERGE_LEDGER_PENDING; HOOKDECK_DESTINATION_MISSING; PROVIDER_QUOTA_UNKNOWN; DOCS_ONLY.


#### نتیجه ACT-20261225-PR134-POSTMERGE-LEDGER
- PR #134 با squash در main ادغام شد؛ merge commit=d2ae39e7ba2fa15d9548df3d431424911b453c02. main و پنج سند پس از ادغام دوباره خوانده شدند.
- fingerprintهای نهایی از یک snapshot: PROJECT_CONTROL=8aedb1c8a5d9782d8305f87a591f95ffb2383fce؛ PROJECT_PLAN=81164ad4d8791dd870318f935036d50c858b4cb1؛ STATE=f3154aaf5b36bb5b42314d355ed9e2d5a95746bd؛ PLAN=8b2648948c3da12548a0b1b80f4f25bb3d2cf70b؛ CURRENT_TASK=500215cab9b8811556d64f333093b5f25fc71133.
- CI نهایی PR #134 run=51830832680 completed/success روی head=6ed4152036a29d7d4df8aa8f3269ff698963b493؛ Pullfrog auto-check run=51830831852 completed/skipped، بنابراین مدل/provider اجرا نشد.
- STATE=47 lines (limit 50)؛ docs/PLAN=4228 chars (limit 4500)؛ CURRENT_TASK=32 lines و یک کار/اقدام بعدی دارد.
- Hookdeck همچنان بدون destination/connection/subscription است؛ 20 درخواست اخیر NO_CONNECTION. تکمیل نیازمند مقصد واقعی و تأیید تغییر است. Quota/cost ارائه‌دهنده‌ها نامعلوم؛ هیچ dispatch، provider call، secret access، billing، Router، PAPER یا معامله انجام نشد.
- وضعیت نهایی: PR134_MERGED; POSTMERGE_READBACK_PASS; CI_PASS; HOOKDECK_ROUTE_BLOCKED_BY_DESTINATION; PROVIDER_QUOTA_UNKNOWN; NO_DISPATCH; NO_SECRET_ACCESS; NO_BILLING/PAPER/TRADE.


### ACT-20261225-PULLFROG-ACTIVATE — پیش از اقدام
- هدف: فعال‌سازی مسیر واقعی Pullfrog برای PR review خواندنی و رفع skipped شدن jobهای dispatch شده توسط Pullfrog App.
- مجوز: درخواست صریح مالک برای تکمیل و فعال‌سازی Pullfrog؛ مالک تأیید کرده App از قبل متصل و providerها رایگان‌اند؛ Hookdeck خارج از محدوده.
- مبنای main: 002e779aa7cf10277c156f34ef47922cdec8d72e; شاخه مستقل: feat/pullfrog-activate-readonly-20261225.
- fingerprint پنج سند از snapshot main: PROJECT_CONTROL=8aedb1c8a5d9782d8305f87a591f95ffb2383fce؛ PROJECT_PLAN=81164ad4d8791dd870318f935036d50c858b4cb1؛ STATE=f3154aaf5b36bb5b42314d355ed9e2d5a95746bd؛ PLAN=8b2648948c3da12548a0b1b80f4f25bb3d2cf70b؛ CURRENT_TASK=500215cab9b8811556d64f333093b5f25fc71133.
- تشخیص: workflow run=51830984506 توسط actor رسمی pullfrog[bot] با conclusion=skipped؛ شرط job فقط confirmation/prompt دقیق را می‌پذیرد، اما app dispatch آن‌ها را ارسال نکرده است.
- تغییر محدود: actor رسمی pullfrog[bot] مجاز به job خواندنی؛ اجرای دستی همچنان confirmation دقیق؛ default provider به Nabeghe/nabeghe-free؛ push/shell disabled و بدون schedule/auto-merge.
- وضعیت پیش از اقدام: APP_CONNECTED_PER_OWNER; PROVIDERS_FREE_PER_OWNER; PULLFROG_JOB_SKIPPED; NO_SECRET_ACCESS; NO_PROVIDER_RETRY.


#### نتیجه ACT-20261225-PULLFROG-ACTIVATE
- PR #136 با squash در main ادغام شد؛ merge commit=e2905245808291681d01f328c37a8732eaf7f91d؛ head نهایی=70d785e865a188599b48114462add2ba2d1d8889.
- CI کنترل‌سنتر run=51832556583 completed/success روی head نهایی. Pullfrog status check مربوط به PR #136 به‌علت superseded شدن skipped شد و workflow از نسخه قبلی main اجرا شده بود؛ بنابراین inference مدل هنوز اثبات نشده است.
- main پس از ادغام بازخوانی شد؛ workflow شرط actor رسمی pullfrog[bot] را دارد و provider پیش‌فرض nabeghe است. push/shell disabled، contents:read، بدون schedule/auto-merge.
- هیچ secret read/write، provider retry، billing، Router، PAPER یا معامله انجام نشد.
- وضعیت: PR136_MERGED; CI_PASS; PULLFROG_ACTIVATION_CONFIG_ON_MAIN; MODEL_EXECUTION_PENDING_NEXT_PR; NO_SECRET_ACCESS; NO_BILLING/PAPER/TRADE.


### ACT-20261226-PULLFROG-RUN-VERIFY — ثبت نتیجه اجرا
- زمان: 2026-12-25 UTC (ثبت مستندات: 2026-12-26).
- هدف: ثبت نتیجه Pullfrog run مربوط به PR #137 و تفکیک موفقیت inference از تکمیل بازبینی فنی PR.
- مجوز: دستور صریح مالک برای ادامه کار و تکمیل چرخه مستندسازی/PR؛ فقط مستندات و CI، بدون اجرای مدل جدید.
- مبنای main هنگام بازخوانی: e2905245808291681d01f328c37a8732eaf7f91d. پنج سند کامل از main خوانده شدند: PROJECT_CONTROL=8e4af568a377a9cb1481611d7f7afb9a357fd90a؛ PROJECT_PLAN=81164ad4d8791dd870318f935036d50c858b4cb1؛ STATE=338b7cf8f9608f4765bf71e6d0762006860add4c؛ PLAN=09363bda1c9d8a353e2222713f112627f93c6ca9؛ CURRENT_TASK=7aed9e31afb2da08d53774f25a0f1556a152a749.
- شواهد: PR #137 head=4bd0ee92379510cf832da13b1f599d5f77c37c69؛ Pullfrog run=51832703546 completed/success، actor=pullfrog[bot]، model=openai-compatible/nabeghe. Log دو مرحله توکن را ثبت می‌کند: 25,745 input + 922 output و 10,289 input + 710 output؛ مجموع 37,666 توکن.
- محدودیت نتیجه: PR #137 مستنداتی بود؛ عامل فقط وضعیت working tree را بررسی و no_review_needed گزارش کرد. بنابراین inference موفق ثابت است، اما بازبینی فنی PR کدنویسی ثابت نیست. هزینه/موجودی هدیه/quota واقعی از log قابل تعیین نیست.
- کنترل‌ها: workflow در main از contents:read و push/shell disabled استفاده می‌کند؛ در log هیچ push یا shell اجرا نشده است. هیچ secret خوانده/تغییر داده نشد.
- اقدام بعدی: PR #137 را پس از CI موفق و اصلاح مستندات ادغام کن؛ سپس برای بازبینی PR کدنویسی، تا روشن‌شدن هزینه/سهمیه اجرای مدل جدید انجام نده.
- وضعیت: MODEL_INFERENCE_CONFIRMED; CODE_REVIEW_NOT_YET_CONFIRMED; PROVIDER_COST_AND_QUOTA_UNKNOWN; DOCS_UPDATE_PENDING; NO_NEW_DISPATCH; NO_SECRET_ACCESS; NO_BILLING/PAPER/TRADE.
 

### ACT-20261227-ARCHIVE-EXTRAS — پاکسازی نهایی و فعال‌سازی Pullfrog

- زمان: 2026-12-27 UTC.
- هدف: آرشیو اجزای غیرضروری، حذف داده‌های حجیم پس از بکاپ، و ثبت وضعیت نهایی Pullfrog.
- مجوز: دستور صریح مالک برای آرشیو گزینشی، حفظ هسته ضدفراموشی و حفظ Pullfrog؛ ثبت این رکورد و تکمیل مستندات در شاخه مستقل.
- مبنای main: `81669d9676575b01539de24b5de1b28ffbc4dd82`. شاخه کاری: `chore/changelog-ledger-2026-12-27`.
- گیت پنج‌سندی از همان snapshot main؛ fingerprintهای SHA-256 که در Pullfrog run #35 ثبت شده‌اند (محتوای پنج سند در main پس از PR #139 با همان Git blob IDs باقی مانده است):
  - `PROJECT_CONTROL.md`: chars=152400; sha256=`9cb3722e7ddce5cf3eb6e1daa47a298ea5c87a455d948270c5be0233e51f67e7`.
  - `PROJECT_PLAN.md`: chars=47959; sha256=`5c8bb90a967f99990a72ef6f231e9f50af3d6d55552a5cab8cc67e879babb5e1`.
  - `docs/STATE.md`: chars=3827; sha256=`879420853bc58b97718aa782783a3bb93114e07eca204790d2ef124af4a12688`.
  - `docs/PLAN.md`: chars=4157; sha256=`135946f6e0ba6674cb19424e8e7429c215070735ff6191f1bff6acea1c074a8e`.
  - `docs/CURRENT_TASK.md`: chars=1847; sha256=`620c196db8461115c412da4508b6a89d4e3ef61165be2935ce23a4e7507e7ec4`.
- اقدام‌ها:
  - انتقال ۱۹ فایل از docs و reports به `archive/2026-12-27/`؛ مقایسه GitHub وضعیت شاخه را تأیید کرد.
  - انتقال `control_center_tests.yml`, `control_center/`, `research/`, `exchanges/`, اسکریپت‌ها و تست‌های اضافی به `archive/2026-12-27/`؛ این مرحله در PR #139 ثبت شده است.
  - حذف `recovered_data/`, `recovered_strategies/`, `data/` پس از بکاپ بیرونی؛ صحت bundle و پاکسازی محلی طبق گزارش مالک.
  - حفظ `pullfrog.yml`, هسته ضدفراموشی, `scripts/project_control.py`, `scripts/pullfrog_context.py`, تست‌های مرتبط, `projects/sasan_mehregan_media/`, `reports/control_center/action_ledger.md`.
  - Merge شدن PR #139؛ merge commit=`81669d9676575b01539de24b5de1b28ffbc4dd82`.
  - حذف حدود ۱۵۰ شاخه قدیمی remote طبق گزارش مالک، پس از تأیید بکاپ bundle؛ بدون بازنویسی تاریخچه.
- شواهد Pullfrog:
  - اجرای دستی #34: run=`52158710818`, actor=`David212law`, conclusion=`success`; context builder پنج سند را با `PULLFROG_CONTEXT_READY` تأیید کرد.
  - اجرای خودکار PR #139، #35: run=`52162250012`, actor=`pullfrog[bot]`, conclusion=`success`; context builder پنج سند را با `PULLFROG_CONTEXT_READY` تأیید کرد.
  - هر دو log نشان می‌دهند Groq با HTTP 413 و محدودیت 8,000 TPM (درخواست‌های 13,214 و 13,320) شکست خورد و مرحله Nabeghe با مدل `nabeghe/free` اجرا و موفق شد؛ مرحله Z.ai در هر دو run skipped بود، بنابراین fallback سوم هنوز عملاً آزموده نشده است.
  - موفقیت job، اجرای inference را تأیید می‌کند؛ موجودی هدیه، هزینه صفر یا quota باقیمانده Nabeghe را اثبات نمی‌کند. هیچ مقدار secret خوانده یا چاپ نشد.
- محدودیت فعلی: workflow fallback خودکار را دارد، اما اسناد کنترل قدیمی‌تر هنوز در بخش‌هایی Nabeghe پیش‌فرض/انتخاب دستی و توقف تا اثبات quota را ثبت می‌کنند؛ همگام‌سازی اسناد وضعیت و کنترل باید در اقدام جداگانه انجام شود.
- وضعیت: `ARCHIVE_DONE`; `BACKUP_VERIFIED_PER_OWNER`; `PR139_MERGED`; `REMOTE_BRANCHES_CLEANED_PER_OWNER`; `NO_HISTORY_REWRITE`; `PULLFROG_RUN34_AND_RUN35_SUCCESS`; `GROQ_413`; `NABEGHE_SUCCESS`; `ZAI_NOT_EXERCISED`; `PROVIDER_COST_QUOTA_UNKNOWN`; `NO_SECRET_ACCESS`; `NO_BILLING/TRADE`.


### ACT-20261228-PR139-LEDGER-CLOSE — پیش‌ثبت تکمیل شاخه آرشیو

- زمان: 2026-12-28 UTC.
- هدف: تکمیل شاخه `chore/changelog-ledger-2026-12-27` با PR به main، بررسی CI و اجرای خودکار Pullfrog، و در صورت عبور همه گیت‌ها ادغام و پاکسازی شاخه محلی/remote.
- مجوز: دستور صریح و جاری مالک در گفت‌وگوی 2026-12-28 برای انجام تمام مراحل گزارش انتقال، شامل ساخت PR، بررسی Pullfrog و Merge؛ بدون درخواست تأیید تکراری.
- مبنای کنترل: main=`81669d9676575b01539de24b5de1b28ffbc4dd82`؛ پنج سند کامل از همین snapshot خوانده شدند. Git blob IDs: PROJECT_CONTROL=`8e4af568a377a9cb1481611d7f7afb9a357fd90a`; PROJECT_PLAN=`81164ad4d8791dd870318f935036d50c858b4cb1`; STATE=`45938672d0838e20c06fd6deaefd3ef4ce267209`; PLAN=`09363bda1c9d8a353e2222713f112627f93c6ca9`; CURRENT_TASK=`01848665828b9b24784bb935412a4ad60f910e27`.
- SHA-256 پنج سند، مطابق fingerprint اجرای Pullfrog #35 برای همین snapshot: PROJECT_CONTROL=`9cb3722e7ddce5cf3eb6e1daa47a298ea5c87a455d948270c5be0233e51f67e7`; PROJECT_PLAN=`5c8bb90a967f99990a72ef6f231e9f50af3d6d55552a5cab8cc67e879babb5e1`; STATE=`879420853bc58b97718aa782783a3bb93114e07eca204790d2ef124af4a12688`; PLAN=`135946f6e0ba6674cb19424e8e7429c215070735ff6191f1bff6acea1c074a8e`; CURRENT_TASK=`620c196db8461115c412da4508b6a89d4e3ef61165be2935ce23a4e7507e7ec4`.
- وضعیت پیش از اقدام: شاخه سه commit جلوتر از main و بدون عقب‌ماندگی؛ دو فایل CHANGELOG و action_ledger دارای ورودی ACT-20261227 هستند؛ PR متناظر هنوز وجود ندارد.
- ریسک/کنترل: Pullfrog روی PR خودکار اجرا می‌شود؛ مالک رایگان‌بودن Nabeghe/Groq/Z.ai را تأیید کرده است. فقط اجرای موجود در providerهای انتخاب‌شده؛ هیچ Router، billing، خرید، پرداخت، auto-reload، secret read/write، permission change، push agent، shell agent، PAPER یا معامله واقعی مجاز نیست. در خطای 402/billing/credential یا quota exhaustion، fallback پولی ممنوع و اجرای متأثر متوقف می‌شود.
- دامنه: فقط تغییرات مستنداتی/rename موجود در شاخه؛ هیچ تغییر workflow، secret، permission یا منطق معاملاتی.
- وضعیت پیش از اقدام: `PREPARED`; `FIVE_DOC_GATE_PASS`; `OWNER_AUTHORIZATION_PRESENT`; `NO_PR_YET`; `NO_SECRET_ACCESS`; `NO_BILLING/TRADE`.
 

### ACT-20261228-POST-PR140-STATE — ثبت نتیجه PR #140 و همگام‌سازی اسناد

- زمان: 2026-12-28 UTC.
- هدف: ثبت نتیجه PR #140، به‌روزرسانی اسناد وضعیت/کنترل Pullfrog پس از اجرای واقعی، و تعیین اقدام بعدی بدون ادعای بازبینی کدِ اثبات‌نشده.
- مجوز: دستور جاری مالک برای تکمیل گزارش، ادغام PR و ادامه مراحل مستندسازی/مدیریت پروژه؛ شاخه مستقل و PR.
- مبنای main: `391fd578ca72f8eea8c3334893e9fe5963fd5e80`. پنج سند از همین snapshot خوانده شدند: PROJECT_CONTROL=`8e4af568a377a9cb1481611d7f7afb9a357fd90a`; PROJECT_PLAN=`81164ad4d8791dd870318f935036d50c858b4cb1`; STATE=`45938672d0838e20c06fd6deaefd3ef4ce267209`; PLAN=`09363bda1c9d8a353e2222713f112627f93c6ca9`; CURRENT_TASK=`01848665828b9b24784bb935412a4ad60f910e27`.
- هدف مستندسازی: همگام‌سازی اختلافات مستندات قدیمی درباره provider پیش‌فرض/زنجیره fallback و ثبت محدودیت اینکه run شماره 36 موفق بود اما PR #140 مستنداتی بود و بازبینی فنی کد را اثبات نمی‌کند.
- دامنه: فقط PROJECT_CONTROL.md، PROJECT_PLAN.md، docs/STATE.md، docs/PLAN.md، docs/CURRENT_TASK.md، docs/PULLFROG_SETUP.md و همین action_ledger.md؛ بدون تغییر workflow، secret، credential، permission، Push/Shell، Fixer Mode، billing، PAPER یا معامله.
- وضعیت پیش از اقدام: `PR140_MERGED`; `PULLFROG_RUN36_SUCCESS`; `DOCS_SYNC_PENDING`; `NO_CODE_REVIEW_YET`; `NO_SECRET_ACCESS`; `NO_BILLING/TRADE`.


## ACT-20261228-DOC-RECOVERY — پیش‌ثبت بازیابی ضدفراموشی
- زمان: 2026-12-28 UTC
- عامل: ChatGPT؛ عملیات GitHub از طریق اتصال مجاز
- هدف: رفع تجاوز بودجه و تعارض اسناد مرجع و همگام‌سازی وضعیت واقعی Pullfrog/PR #142.
- علت: PROJECT_CONTROL.md برابر 153,908 کاراکتر، PROJECT_PLAN.md برابر 48,805 کاراکتر و docs/PLAN.md برابر 4,915 کاراکتر بود؛ CURRENT_TASK و STATE نیز وضعیت Push/Guard را قدیمی نشان می‌دادند.
- محدوده: فقط مستندسازی در شاخه مستقل docs/anti-forgetfulness-recovery-20261228؛ نگهداری نسخه کامل اسناد پیشین در docs/history؛ بازنویسی خلاصه اسناد مرجع و دفتر اقدامات؛ ساخت PR و CI غیرعملیاتی. هیچ Workflow/provider/PAPER/معامله/secret/credential/permission/billing/تنظیم امنیتی تغییر نمی‌کند.
- مجوز: دستور صریح مالک در گفتگو برای رفع موانع و تکمیل کار؛ محدود به بازیابی مستندسازی و مراحل کنترل‌شده.
- snapshot main: e71eaaa86ca957316f6ceccb4c9ca760d0acc2b7
- fingerprints پیش از اقدام: PROJECT_CONTROL=33c9c866c6f118c4743c83e04fd49d62e6d2d2b3; PROJECT_PLAN=56c360a32902bac13022e7bb7fe2b3247737a7cf; STATE=abb4a853386cb7b9e1b5103066e40b18b122c1df; PLAN=26e5616e3b5d6dd6119eb26dc9b5e9cbaca51b93; CURRENT_TASK=bca8f92b5322f876c63f83497eacc0fc09d2f280
- ریسک/کنترل: متن کامل دو سند بزرگ قبل از خلاصه‌سازی در docs/history حفظ می‌شود؛ هیچ سابقه‌ای حذف نمی‌شود؛ هر اختلاف حل‌نشده fail-closed.
- وضعیت پیش از اقدام: APPROVED; DOCUMENTATION-ONLY; NO WORKFLOW/PROVIDER/PAPER/EXCHANGE ACTION.
- وضعیت: RUNNING.


### تکمیل ACT-20261228-DOC-RECOVERY — پس‌ثبت بازیابی ضدفراموشی
- نسخه کامل PROJECT_CONTROL.md و PROJECT_PLAN.md پیش از خلاصه‌سازی در docs/history نگهداری شد؛ سابقه حذف نشد.
- خلاصه‌های اجرایی PROJECT_CONTROL.md، PROJECT_PLAN.md، docs/STATE.md، docs/PLAN.md و docs/CURRENT_TASK.md بازنویسی شدند.
- بودجه نهایی: PROJECT_CONTROL=4409; PROJECT_PLAN=3883; STATE=1912; PLAN=3102; CURRENT_TASK=1322 کاراکتر؛ STATE=34 خط.
- وضعیت PR #142 و مرز بین checks موفق و فعال‌سازی واقعی روی main صریح شد.
- fingerprints نهایی پس از read-back در رکورد تکمیلی پس از CI ثبت می‌شوند.
- وضعیت: DOCUMENTS_UPDATED; PENDING_READBACK_AND_CI.


### ACT-20261228-DOC-RECOVERY — تأیید read-back
- پنج سند از شاخه واحد docs/anti-forgetfulness-recovery-20261228 بازخوانی شدند؛ fingerprintها:
PROJECT_CONTROL.md=2ec01790798ea58451edb3769e7b068ea6b08f2e
PROJECT_PLAN.md=bbf69759299e2ea4a70badc755f6139b4eca2ee3
docs/STATE.md=c9154c789014d74b015b638e97e5663e6ae355f8
docs/PLAN.md=9287920f5bb45e139bff47eb6ebcfe0dcef9b9c3
docs/CURRENT_TASK.md=f89b9e27557f9383b7410221c7224b5e0df97397
- اندازه‌ها: PROJECT_CONTROL=4409؛ PROJECT_PLAN=3883؛ STATE=1912 کاراکتر/34 خط؛ PLAN=3102؛ CURRENT_TASK=1322.
- دو نسخه تاریخی با طول اصلی و blob SHAهای اصلی حفظ شدند: PROJECT_CONTROL=153908 chars؛ PROJECT_PLAN=48805 chars.
- کنترل بودجه فایل‌ها PASS؛ STATE زیر 50 خط؛ CURRENT_TASK یک کار و یک اقدام بعدی دارد.
- وضعیت: PASSED_WITH_EVIDENCE; READY_FOR_DOCUMENTATION_PR; CI_PENDING.


### ACT-20261228-VALIDATOR-REPAIR — پیش‌ثبت اصلاح سازگاری اسناد با validator
- زمان UTC: 2026-12-28
- عامل: ChatGPT از طریق GitHub MCP
- اقدام: بازگرداندن markerها و headingهای اجباری validator واقعی در پنج سند مرجع، بدون حذف تاریخچه.
- هدف/علت: اجرای Pullfrog روی main پیش از provider stage متوقف شد؛ scripts/project_control.py الزام‌های دقیق‌تری از بودجه طول/خط دارد.
- مجوز: موافقت صریح مالک در این گفتگو برای برداشتن موقت الزام Pullfrog و اصلاح مانع؛ هیچ تغییر Ruleset از این اتصال قابل انجام نیست.
- محدوده: شاخه fix/project-control-validator-20261228؛ فقط پنج سند مرجع و action ledger؛ بدون secret، workflow، provider، billing، PAPER، معامله یا دور زدن checks.
- snapshot مبنا: main c52d3505a596684ce904f20e3b26b10f8e19d578.
- fingerprintهای Git blob پس از read-back:
  - PROJECT_CONTROL.md: 9354f73b690dc3d9c0cf4a2c53944368d0cd0264
  - PROJECT_PLAN.md: f325f2fd773ded1674c7eca8e3375f66185c33f1
  - docs/STATE.md: 4bd820ca997693d26ad4a15e06042cdc9737adb1
  - docs/PLAN.md: 564cab1dc83c656cb2e3bb850bb21507b0b2c067
  - docs/CURRENT_TASK.md: 299287daabd4a66e9b303b1967226c0e9676d14f
- بودجه: PROJECT_CONTROL=4415 chars؛ PROJECT_PLAN=3337؛ STATE=1708 chars/34 lines؛ PLAN=3143؛ CURRENT_TASK=1660.
- ریسک/کنترل: فایل‌ها روی شاخه مستقل‌اند؛ ادغام تا read-back، اعتبارسنجی واقعی، checks سبز و بازگردانی required checks متوقف می‌ماند.
- وضعیت پیش از اقدام: DOCUMENTATION_ONLY; NO_SECRET_ACCESS; NO_PROVIDER_CALL; NO_BILLING; NO_PAPER_OR_TRADE; REQUIRED_CHECKS_NOT_BYPASSED.
- وضعیت: RUNNING; PENDING_VALIDATOR_EXECUTION_AND_PR_CHECKS.


### ACT-20261228-PULLFROG-CONTEXT-HEADING — اصلاح خطای heading در اجرای دستی
- زمان UTC: 2026-12-28.
- هدف: رفع توقف Pullfrog پیش از provider stage در اجرای دستی روی شاخه PR145.
- شاهد: run `52321771010`، job `161818092153`، head `e8b358dbec3a534a5be84bbaa57aab1dedac72a1`؛ checkout شاخه درست موفق بود.
- علت قطعی: `scripts/pullfrog_context.py` دقیقاً heading برابر `## E — Pullfrog` را در `docs/PLAN.md` لازم دارد؛ سند دارای heading طولانی‌تر `## E — Pullfrog و Guard` بود، بنابراین استخراج policy با خطای found 0 متوقف شد. هر سه provider skipped شدند؛ این run هیچ‌گونه نتیجه‌ای درباره quota یا اعتبار Groq ندارد.
- اصلاح: فقط heading در `docs/PLAN.md` به مقدار دقیق مورد انتظار تغییر کرد؛ متن سیاست حفظ شد. commit اصلاحی: `194c9b4ab53445a99563d5c3681df34219d275f0`.
- read-back: `docs/PLAN.md` در شاخه کاری دارای دقیقاً یک `## E — Pullfrog` است؛ blob `1daf9376d77e7c7336cc0c5961c7918e00269ae7`.
- دامنه/ایمنی: فقط مستندات در شاخه PR؛ بدون provider call، secret، workflow، Ruleset، merge، PAPER یا معامله.
- وضعیت: HEADING_REPAIRED; PULLFROG_RERUN_PENDING; PROVIDER_NOT_INVOKED_IN_FAILED_RUN.


### ACT-20261230-PULLFROG-PROMPT-DOC-SYNC — پیش‌ثبت اصلاح Prompt و همگام‌سازی ضدفراموشی
- زمان UTC: 2026-12-30.
- عامل: ChatGPT از طریق GitHub connector.
- هدف/علت: رفع ناسازگاری اسناد مرجع با وضعیت پس از PR #153، رساندن متن واقعی منشن به Pullfrog، و ثبت دقیق شواهد T1 و Issue #149.
- مجوز: دستور صریح مالک در همین گفتگو برای حل تعارض اسناد و انجام کارهای باقی‌مانده؛ PR مستقل و بررسی همه checks پیش از merge.
- snapshot مبنا: main=461ed4a65af011823e95311cfda2fd26b650af6c.
- fingerprintهای پنج سند پیش از تغییر (Git blob SHA):
  - PROJECT_CONTROL.md: 9354f73b690dc3d9c0cf4a2c53944368d0cd0264
  - PROJECT_PLAN.md: f325f2fd773ded1674c7eca8e3375f66185c33f1
  - docs/STATE.md: 4bd820ca997693d26ad4a15e06042cdc9737adb1
  - docs/PLAN.md: 1daf9376d77e7c7336cc0c5961c7918e00269ae7
  - docs/CURRENT_TASK.md: 299287daabd4a66e9b303b1967226c0e9676d14f
- شواهد مستقل: PR #153 merged؛ merge commit=461ed4a65af011823e95311cfda2fd26b650af6c؛ patch فقط مدل Groq را به groq/compound تغییر داده است.
- گزارش مالک: Pullfrog run #67 موفق در 4m44s، مدل groq/compound، 559,532 توکن و کشف مسئله مرتبط با T1 در docs/PLAN.md. این گزارش به‌عنوان evidence supplied by owner نگهداری می‌شود.
- شواهد GitHub جداگانه: PR #153 comment شماره 8199342910 می‌گوید run 52610240847 cancelled؛ Issue #149 comment شماره 8160366202 نشان می‌دهد run 52359489668 در Final gate با exit code 1 شکست خورد. بنابراین موفقیت run #67 و نتیجه runهای GitHub مذکور نباید یکی فرض شوند.
- تشخیص validator: scripts/project_control.py در main، marker متنی "T1" را در docs/PLAN.md می‌سنجد؛ سند موجود آن را دارد. heading مستقل ## T1 تا دریافت log دقیق خطا اضافه نمی‌شود.
- محدوده تغییر: .github/workflows/pullfrog.yml، پنج سند مرجع و همین دفتر؛ بدون secret/credential read/write، billing، Router، permission/ruleset change، PAPER، سفارش یا معامله.
- ریسک/کنترل: فقط ورودی prompt؛ push restricted و shell disabled باید در هر سه provider حفظ شوند. هر quota/402/429/credential error موجب توقف امن است.
- وضعیت پیش از اقدام: OWNER_AUTHORIZED; BRANCH_ONLY; FIVE_DOC_GATE_READ; NO_SECRET_ACCESS; NO_BILLING/PAPER/TRADE.
- وضعیت: RUNNING; PENDING_CI_AND_READBACK.


### ACT-20261230-PULLFROG-GROQ-COMPOUND — ثبت وضعیت Groq پس از PR #153
- زمان UTC: 2026-12-30.
- هدف: ثبت تغییر مدل اصلی Groq و علت تغییر TPM.
- مجوز: گزارش انتقال و دستور مالک برای همگام‌سازی وضعیت پروژه.
- شواهد GitHub: PR #153 merged؛ merge commit=461ed4a65af011823e95311cfda2fd26b650af6c؛ patch مدل را از openai/gpt-oss-20b به groq/compound تغییر داده است.
- گزارش مالک از Pullfrog run #67: موفق در 4m44s، 559,532 توکن، مدل groq/compound؛ خروجی گزارش‌شده ناسازگاری T1 در docs/PLAN.md.
- تمایز شواهد: کامنت Pullfrog روی PR #153، run GitHub شماره 52610240847 را cancelled اعلام می‌کند. این run را نباید با run #67 گزارش‌شده از پنل Pullfrog یکی دانست.
- هیچ secret خوانده/چاپ/تغییر داده نشد؛ هیچ billing، paid fallback، PAPER یا معامله انجام نشد.
- وضعیت: GROQ_COMPOUND_MERGED; OWNER_REPORTED_RUN67_SUCCESS; GITHUB_PR153_RUN_CANCELLED; PROVIDER_QUOTA_NOT_INDEPENDENTLY_VERIFIED.

### ACT-20261230-PULLFROG-PROMPT-FIX — اصلاح مسیر Prompt منشن
- زمان UTC: 2026-12-30.
- هدف: عبور متن واقعی منشن از workflow به هر سه provider، بدون جایگزینی compact context برای اجرای دستی read-only.
- مجوز: دستور صریح مالک برای رفع تعارض اسناد و تکمیل کارهای باقی‌مانده.
- snapshot مبنا: main=461ed4a65af011823e95311cfda2fd26b650af6c؛ شاخه=fix/pullfrog-prompt-and-doc-sync-20261230.
- تغییر: هر سه مرحله Groq/Z.ai/Nabeghe از inputs.prompt استفاده می‌کنند مگر خالی یا RUN_READ_ONLY_TEST؛ در غیر این صورت steps.context.outputs.prompt حفظ می‌شود.
- فایل‌ها: .github/workflows/pullfrog.yml؛ PROJECT_CONTROL.md؛ PROJECT_PLAN.md؛ docs/STATE.md؛ docs/PLAN.md؛ docs/CURRENT_TASK.md؛ این ledger.
- شواهد: PR #155؛ head=c027e28e99bae22025162ea07d0bbd078a0ac30c. Guard check=success؛ Pullfrog check هنگام ثبت هنوز in_progress؛ auto-merge squash فعال و مشروط به checks.
- کنترل‌ها: push restricted و shell disabled حفظ شدند؛ بدون secret/credential read/write، billing، Router، PAPER، معامله یا bypass.
- وضعیت: PROMPT_PATCHED; DOCS_SYNCED; PR155_OPEN; GUARD_PASS; PULLFROG_CHECK_PENDING; AUTO_MERGE_WAITING_FOR_REQUIRED_CHECKS.
- اقدام بعدی: read-back نتیجه checks و ادغام خودکار فقط در صورت سبز بودن همه checks؛ سپس تست واقعی Issue #149.


### ACT-20261230-GROQ-MODEL-RETIREMENT — اصلاح مدل اصلی Groq پس از تأیید deprecation
- زمان UTC: 2026-12-30.
- هدف/علت: رفع خطای provider در run 52806508069؛ لاگ GitHub نشان می‌دهد درخواست‌ها با پیام 429 موقتاً overloaded شکست خوردند، اما مدل تنظیم‌شده groq/compound طبق مستندات رسمی Groq در 2026-09-21 decommission شده است.
- شواهد: run=52806508069؛ job=163457032910؛ commit اجراشده=461ed4a (main). لاگ نشان می‌دهد Groq و Z.ai هر دو 429 داده‌اند؛ متن پاسخ برای Z.ai/مرحله نهایی «The service may be temporarily overloaded, please try again later (429)» است. این متن به‌تنهایی اثبات quota exhaustion نیست.
- مستند رسمی Groq: groq/compound و compound-mini در 2026-09-21 از سرویس خارج شده‌اند؛ openai/gpt-oss-120b در فهرست مدل‌های پشتیبانی‌شده فعلی است. سابقه پروژه نیز اجرای موفق openai/gpt-oss-120b با Groq را ثبت کرده است.
- تغییر مجاز: فقط شاخه fix/pullfrog-prompt-and-doc-sync-20261230 و PR #155؛ جایگزینی مدل منسوخ با openai/gpt-oss-120b، حفظ Groq primary، Z.ai fallback، Nabeghe manual only، prompt forwarding، push restricted و shell disabled. بدون secret/credential access، billing، Router، paid fallback، PAPER یا معامله.
- کنترل: عدم اجرای مجدد خودکار تا پایان CI و بازبینی تنظیمات؛ هر 429 واقعی مجدداً با پیام و کد provider تفکیک شود.
- وضعیت: PRE_REGISTERED; BRANCH_ONLY; NO_SECRET_ACCESS; NO_BILLING; NO_PAPER_OR_TRADE.


### ACT-20261230-GROQ-MODEL-RETIREMENT — پس‌ثبت اصلاح مدل Groq
- نتیجه: در شاخه PR #155 مقدار OPENAI_COMPATIBLE_GROQ_MODEL از groq/compound به openai/gpt-oss-120b تغییر کرد؛ Groq primary حفظ شد.
- Z.ai glm-4.7-flash به‌عنوان fallback و Nabeghe به‌صورت manual only باقی ماندند.
- Prompt forwarding در هر سه provider، push: restricted و shell: disabled حفظ شدند.
- read-back: workflow در شاخه fix/pullfrog-prompt-and-doc-sync-20261230 مدل openai/gpt-oss-120b را نشان می‌دهد؛ مقدار groq/compound دیگر در workflow وجود ندارد.
- commit آخر شاخه هنگام ثبت: 9093853a1de39c5541e4848d7c6783d4eaee5fb4؛ PR #155 باز و ادغام‌نشده است.
- Guard run مربوط به head جدید: 52807565058 در وضعیت queued هنگام read-back؛ نتیجه Pullfrog check هنوز تأیید نشده است.
- اندازه اسناد read-back: PROJECT_CONTROL=4608 chars؛ PROJECT_PLAN=3795؛ STATE=2306 chars/38 lines؛ PLAN=3861؛ CURRENT_TASK=1798. PLAN زیر 4500، STATE زیر 4000/50 خط، CURRENT_TASK زیر 5500.
- محدودیت: هیچ provider call جدید، rerun، merge، Issue #149 comment، secret read/write، billing، Router، PAPER یا معامله انجام نشد.
- وضعیت: MODEL_UPDATED_IN_PR; READBACK_PASS; CI_PENDING; NO_MERGE.


### ACT-20261230-GROQ-HISTORICAL-RUN-ROOT-CAUSE — تطبیق اجرای موفق کلی با نتیجه واقعی provider
- مبنای بررسی: main snapshot 461ed4a65af011823e95311cfda2fd26b650af6c؛ پنج سند اجباری از همین ref خوانده شدند.
- Run #67 / 52610328281 (2026-12-29): job کلی success، اما لاگ provider صریحاً می‌گوید groq/compound در 404 موجود نیست/دسترسی ندارد؛ سپس Z.ai glm-4.7-flash اجرا شد و Pullfrog task را تکمیل کرد. بنابراین run success معادل Groq success نیست.
- Run #69 / 52806508069 (2026-12-30): groq/compound همان 404؛ Z.ai سپس 429؛ final gate شکست خورد.
- Run #34 / 52158710818 (2026-12-27): Groq model openai/gpt-oss-120b (workflow alias groq/openai/gpt-oss-120b) پاسخ 413 داد: Requested 13214 tokens > TPM limit 8000؛ Nabeghe fallback اجرا شد. این یک مانع مستقل از retirement مدل Compound است.
- نتیجه تفکیکی: (1) groq/compound: retired/404؛ (2) مدل جایگزین gpt-oss-120b: باید context/request size زیر TPM واقعی تنظیم شود؛ (3) Z.ai: 429 overload/rate-limit پیام داده، نه شاهد اتمام quota؛ (4) Run #70 / 52807525311 برای Review PR #155 به‌علت BlobNotFound در job failure شد و به provider/model نرسید.
- مستند رسمی Groq: groq/compound و compound-mini در 2026-09-21 decommission شده‌اند؛ https://console.groq.com/docs/deprecations و https://console.groq.com/docs/compound/systems/compound
- هیچ secret/key خوانده یا تغییر داده نشد؛ هیچ provider retry، workflow dispatch جدید، billing، merge، issue comment، PAPER یا معامله انجام نشد.
- اقدام بعدی پیشنهادی: حفظ openai/gpt-oss-120b به‌عنوان مدل Groq؛ اصلاح کنترل‌شده اندازه ورودی/context و حداکثر خروجی با توجه به سقف 8,000 TPM ثبت‌شده، سپس فقط پس از بررسی diff/Guard، یک تست read-only با مجوز کنترل‌شده. هرگز بازگرداندن groq/compound.
- وضعیت: ROOT_CAUSE_CONFIRMED; NO_PROVIDER_RETRY; NO_MERGE.
