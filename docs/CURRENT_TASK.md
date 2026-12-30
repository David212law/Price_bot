# کار جاری Price_bot

## کار جاری
تکمیل پذیرش PR #155 پس از بررسی checks مربوط به head جدید؛ سپس آزمون کنترل‌شده Issue #149 پس از merge مجاز.

## وضعیت
- مبنای main: 461ed4a65af011823e95311cfda2fd26b650af6c؛ PR #153 ادغام شده است.
- PR #155: شاخه fix/pullfrog-prompt-and-doc-sync-20261230؛ head هر بار از metadata زنده PR خوانده شود.
- Prompt هر سه provider به inputs.prompt مشروط شده و پنج سند/ledger همگام شده‌اند.
- Guard برای head فعلی PR #155 در run #31 (52807719874) موفق است؛ اما Pullfrog Review run #70 (52807525311) با BlobNotFound شکست خورد. هیچ provider test تازه‌ای انجام نشده.
- Groq primary openai/gpt-oss-120b؛ Z.ai fallback glm-4.7-flash؛ Nabeghe manual only. groq/compound بازنشسته و درخواست‌هایش 404 می‌گیرند. مدل جایگزین باید با بودجه TPM واقعی (در سابقه: 8,000 TPM) سازگار باشد.
- run #67 در کل موفق بود، اما Groq/compound در آن 404 داد و Z.ai پاسخ را تکمیل کرد؛ پس موفقیت کلی، موفقیت Groq نیست. run #69 نیز Groq/compound=404 و Z.ai=429. run #34 با Groq openai/gpt-oss-120b به‌علت 13,214>8,000 TPM خطای 413 داشت و Nabeghe fallback شد.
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
