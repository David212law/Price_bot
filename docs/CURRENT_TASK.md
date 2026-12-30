# کار جاری Price_bot

## کار جاری
تکمیل پذیرش PR #155 پس از بررسی checks مربوط به head جدید؛ سپس آزمون کنترل‌شده Issue #149 پس از merge مجاز.

## وضعیت
- مبنای main: 461ed4a65af011823e95311cfda2fd26b650af6c؛ PR #153 ادغام شده است.
- PR #155: شاخه fix/pullfrog-prompt-and-doc-sync-20261230؛ head 9093853a1de39c5541e4848d7c6783d4eaee5fb4.
- Prompt هر سه provider به inputs.prompt مشروط شده و پنج سند/ledger همگام شده‌اند.
- پس از اصلاح مدل Groq، Guard run شماره 52807565058 برای head جدید queued است؛ وضعیت نهایی Pullfrog check هنوز تأیید نشده. auto-merge فقط پس از عبور همه checks مجاز است.
- Groq primary openai/gpt-oss-120b؛ Z.ai fallback glm-4.7-flash؛ Nabeghe manual only. مدل groq/compound بازنشسته شده است.
- گزارش مالک از run #67: موفق در 4m44s و 559,532 توکن؛ PR #153 run 52610240847 در GitHub جداگانه cancelled ثبت شده است.
- Issue #149: run 52359489668 در Final gate شکست خورد؛ label موفق هنوز اثبات نشده است.
- Validator فعلی marker متنی T1 را می‌سنجد و docs/PLAN.md آن را دارد؛ heading مستقل ## T1 بدون log دقیق اضافه نمی‌شود.
- بدون secret/credential access، billing، Router، PAPER یا معامله.

## محدوده و ایمنی
- فقط PR کنترل‌شده؛ بدون force push، بازنویسی تاریخچه، secret/permission/ruleset change یا bypass.
- shell disabled؛ push restricted؛ Groq primary، Z.ai fallback، Nabeghe manual only.
- هیچ fallback پولی یا auto-reload مجاز نیست.

## اقدام بعدی
پس از پایان Pullfrog check، نتیجه هر دو check را بازخوانی کن؛ در صورت موفقیت auto-merge squash را از read-back تأیید کن؛ سپس در Issue #149 منشن آزمایشی بگذار و بررسی کن label واقعاً اضافه شده باشد.

## معیار تکمیل
1. PR #155 روی main ادغام شود فقط پس از Guard و Pullfrog سبز.
2. پنج سند از snapshot واحد همگام و در بودجه باشند.
3. push restricted و shell disabled حفظ شوند.
4. Issue #149 واقعاً label بگیرد؛ صرف پاسخ bot کافی نیست.
