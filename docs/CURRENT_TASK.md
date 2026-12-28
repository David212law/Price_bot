# کار جاری Price_bot

## کار جاری
تکمیل ایمن PR #142 برای Guard و Push محدود؛ پیش از آماده‌سازی/ادغام، Guard باید در Ruleset شاخه main به‌عنوان required status check افزوده شود و Pullfrog check نیز سبز شود.

## وضعیت
- شاخه: `feat/guard-and-restricted-push`; PR #142: https://github.com/David212law/Price_bot/pull/142؛ وضعیت Draft و باز.
- آخرین تغییر اجرایی Guard روی شاخه آزمایش شد؛ دو run نهایی `52312578076` و `52312579817` با conclusion=success روی head مربوط به تغییرات اجرایی تکمیل شدند. commit بعدی فقط ثبت شواهد است.
- PR توسط مالک ساخته شده است؛ بنابراین اجراها مسیر non-Pullfrog را skip کردند. آزمون واقعی PR از طرف `pullfrog[bot]` هنوز انجام نشده است.
- Ruleset فعال main (ID 30702888) فقط check با نام pullfrog را required کرده؛ guard هنوز required نیست.
- ابزار GitHub متصل امکان خواندن ruleset را دارد، اما امکان ویرایش آن را ندارد؛ PR عمداً Draft مانده تا Guard قابل دورزدن نباشد.
- docs/PLAN.md برابر 3,139 کاراکتر؛ هر سه مرحله Pullfrog دارای push=restricted و shell=disabled؛ auto فقط Groq→Nabeghe؛ Z.ai فقط دستی.
- هیچ Pullfrog model run، Secret/credential، billing، تنظیم Console، PAPER یا معامله انجام نشده است.

## اقدام بعدی
در Ruleset فعال main، check اجباری `guard` را در کنار `pullfrog` اضافه کن؛ سپس PR #142 را Ready کن، موفقیت هر دو check را بررسی کن و فقط پس از سبزشدن هر دو ادغام کن.

## معیار تکمیل
1. guard و pullfrog هر دو required و سبز باشند.
2. docs/PLAN.md زیر سقف و هر سه مرحله push=restricted/shell=disabled.
3. Z.ai فقط دستی و خارج از auto chain.
4. PR #142 ادغام و همه فایل‌ها از main بازخوانی شوند؛ نتیجه نهایی در action_ledger ثبت شود.
