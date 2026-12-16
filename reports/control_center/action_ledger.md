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
- وضعیت نهایی: PASSED_WITH_EVIDENCE; PR #49 با تأیید جداگانه مالک و روش squash ادغام شد؛ merge commit `1c8052db774902b41b2c2940e92290582114c05c`. هیچ پیام Bale، dispatch عملیاتی، PAPER، سفارش یا عملیات صرافی انجام نشد.


### ACT-20261217-009 — همگام‌سازی اسناد پس از ادغام PR #49
- زمان: 2026-12-16 UTC
- هدف: ثبت نتیجه ادغام PR #49 در وضعیت جاری و دفتر پایدار.
- علت: PR #49 با squash در main ادغام شده و وضعیت اسناد باید با شواهد واقعی هماهنگ شود.
- محدوده: فقط docs/STATE.md، docs/CURRENT_TASK.md و reports/control_center/action_ledger.md در شاخه مستنداتی؛ PR، CI و read-back. چهارچوب اهداف و PROJECT_CONTROL.md تغییر نمی‌کند.
- مجوز: تأیید صریح مالک برای همگام‌سازی مستندات پس از ادغام PR #49؛ ادغام PR مستنداتی جدید نیازمند تأیید جداگانه است.
- پنج سند مرجع پیش از اقدام از main خوانده شدند: PROJECT_CONTROL.md `3ff88b4a30271411f521d634dd8efef79d221914`; PROJECT_PLAN.md `1ea5618b4e7a77ae1c4dab7f50a3daf752c9ce18`; docs/STATE.md `4aaa0a7ad38439d924ffc695530f5f69a071453d`; docs/PLAN.md `a612bd9ba4abac645d687199f2ef2294cc3428d5`; docs/CURRENT_TASK.md `df066a748adcca7e7fe6177b4966a0107d5e905e`.
- شواهد ادغام: PR #49؛ merge commit `1c8052db774902b41b2c2940e92290582114c05c`; CI run `49907128181` روی head `f7bc70b027d20501b453ed8ee1da7de6ebb24fc5` موفق؛ 71 تست.
- ریسک/اثر: فقط مستندات و دفتر اقدام؛ بدون تغییر کد/Workflow/Gateway/Secret/credential؛ بدون پیام Bale، dispatch، PAPER، سفارش یا عملیات صرافی.
- وضعیت پیش از اقدام: APPROVED; DOCS/PR/CI ONLY; NO MERGE; NO LIVE BALE; NO PAPER/ORDER/EXCHANGE ACTION.
- وضعیت جاری: RUNNING; این رکورد پیش از به‌روزرسانی مستندات ثبت شد.

#### تکمیل ACT-20261217-009
- نتیجه: وضعیت PR #49 در STATE و CURRENT_TASK به‌روزرسانی شد؛ PR #49 merged=true و commit ادغام با GitHub تطبیق داده شد.
- read-back شاخه: PROJECT_CONTROL.md `3ff88b4a30271411f521d634dd8efef79d221914` و PROJECT_PLAN.md `1ea5618b4e7a77ae1c4dab7f50a3daf752c9ce18` بدون تغییر؛ docs/STATE.md `85c261c5720012dd100c326e55df05aaaf5b7c19` با 50 خط محتوایی؛ docs/PLAN.md `a612bd9ba4abac645d687199f2ef2294cc3428d5` بدون تغییر؛ docs/CURRENT_TASK.md `ac141a815bee84ec1976c584e62ef4648bb2c662`؛ دفتر اقدامات بازخوانی شد.
- وضعیت نهایی: DOCS_SYNCED_IN_BRANCH; PR/CI STATUS TO BE VERIFIED; NO_OPERATIONAL_ACTION.


### ACT-20261217-010 — همگام‌سازی وضعیت پس از PR #51
- زمان: 2026-12-17 UTC
- هدف: تکمیل همگام‌سازی اسناد موجود در PR #50 با وضعیت واقعی main پس از ادغام PR #51 و ثبت نتیجه آزمون تشخیصی Groq.
- علت: STATE و CURRENT_TASK در شاخه main هنوز PR #49 را ادغام‌نشده اعلام می‌کنند و از PR #51 و اجرای تشخیصی اخیر خبر ندارند؛ PR #50 از قبل باز است و از ایجاد PR تکراری جلوگیری می‌شود.
- محدوده: فقط docs/STATE.md، docs/CURRENT_TASK.md و همین دفتر append-only در شاخه موجود PR #50؛ به‌روزرسانی توضیحات همان PR و read-back. بدون تغییر PROJECT_CONTROL.md، PROJECT_PLAN.md، docs/PLAN.md، کد، Workflow یا تنظیمات.
- مجوز: تأیید صریح مالک در گفتگو برای آماده‌سازی اصلاح محدود مستندات در قالب PR؛ این مجوز شامل merge یا اجرای Workflow/آزمون جدید نیست.
- پنج سند مرجع پیش از اقدام از main خوانده شدند: PROJECT_CONTROL.md `3ff88b4a30271411f521d634dd8efef79d221914`; PROJECT_PLAN.md `1ea5618b4e7a77ae1c4dab7f50a3daf752c9ce18`; docs/STATE.md `4aaa0a7ad38439d924ffc695530f5f69a071453d`; docs/PLAN.md `a612bd9ba4abac645d687199f2ef2294cc3428d5`; docs/CURRENT_TASK.md `df066a748adcca7e7fe6177b4966a0107d5e905e`.
- وضعیت مبنا: main `1f2e160d4c92e6dd7606f77cb45b32a6eba20a14`; PR #50 باز، شاخه `docs/sync-pr49-merged-status-20261217`، head پیش از این اقدام `b0885f7772fbe2224bcb030cea823a77624ef081`.
- شواهد: PR #49 merged در `1c8052db774902b41b2c2940e92290582114c05c`; PR #51 merged در `1f2e160d4c92e6dd7606f77cb45b32a6eba20a14`. Groq run `49915590856`؛ دو درخواست بدون tools/tool_choice با HTTP 403 و Cloudflare code 1010 رد شدند؛ علت قطعی از artifact معلوم نیست.
- ریسک/اثر: فقط مستندات/دفتر در شاخه PR موجود؛ بدون تغییر main، کد، Workflow، Gateway، Secret، credential یا تنظیمات؛ بدون پیام Bale، dispatch جدید، PAPER، سفارش یا عملیات صرافی.
- وضعیت پیش از اقدام: APPROVED; UPDATE EXISTING DOCS PR ONLY; NO MERGE; NO WORKFLOW RUN/CHANGE; NO LIVE BALE; NO PAPER/ORDER/EXCHANGE ACTION.
- وضعیت: RUNNING; این رکورد پیش از اصلاح دو سند ثبت شد.


#### تکمیل ACT-20261217-010
- نتیجه: STATE و CURRENT_TASK در شاخه PR #50 با وضعیت PR #49 و #51 و نتیجه run `49915590856` همگام شدند؛ هیچ نتیجه موفقیت برای آزمون Groq ادعا نشد.
- read-back نهایی: پنج سند مرجع در main پیش از اقدام خوانده شدند؛ STATE در شاخه PR برابر 50 خط است. فقط docs/STATE.md، docs/CURRENT_TASK.md و reports/control_center/action_ledger.md تغییر داده شدند؛ PROJECT_CONTROL.md، PROJECT_PLAN.md و docs/PLAN.md بدون تغییر باقی ماندند.
- وضعیت نهایی: DOCS_UPDATED_IN_EXISTING_PR; PR/DIFF REVIEW PENDING; NO MERGE; NO WORKFLOW CHANGE/RERUN; NO OPERATIONAL ACTION.
