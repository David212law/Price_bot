# وضعیت جاری پروژه Price_bot

> آخرین به‌روزرسانی: 2026-12-18 (UTC)
> اعتبار: تا 2026-12-21؛ پس از آن پنج سند مرجع دوباره خوانده شوند.
> مرجع نهایی: `PROJECT_CONTROL.md` و `PROJECT_PLAN.md` در شاخه هدف.

## مأموریت
پژوهش و PAPER قابل ممیزی، ابزارمحور و کم‌کد برای Aster، Hyperliquid، KuCoin و Wallex؛ هیچ معامله واقعی مجاز نیست؛ فقط PAPER.

## فاز و وضعیت
- PR #52 با squash در main ادغام شد: `2e58741f7eb985420e0e14b8b78da779af7e39c2`.
- PR #55 با squash ادغام شد: `ce69ffe27f6053b4083ac014e47142bb4be4aff8`؛ import مستقیم عامل گزارش‌دهی و نشانگر دقیق PAPER-only در STATE اصلاح شدند.
- PR #57 خطای `tool_choice_conflict` را به fallback هدایت کرد؛ PR #71 با squash در main ادغام شد: `04099f0c19f33b7575815fb412b4870c6f89b1eb`؛ fallback محدود `tool_call_schema` فقط برای درخواست اولیه و schemaهای read-only فعال شد؛ CI نهایی run `50246375223` با 93 تست موفق بود. علت دقیق خطای اولیه Groq به‌دلیل redaction نامشخص باقی مانده است.
- PR #66 با squash ادغام شد: `b432b65dfe4a8a9f758745946651c99e6b229528`؛ شواهد آزمون واقعی ورودی Bale و قواعد ضدفراموشی برای تفسیر READ_ONLY_CONTENT ثبت شدند. PR #67 با squash در `5db0a32119a250fa0e425661fc148dd2d6d83c46` ادغام شد؛ سقف source-read پنج سند 250,000 و CI run `50186359725` موفق. PR #68 و #69 با squash در `41401014346b360fa4135d9ad8e42ce19cf01db0` و `d61d1fd4f18f9054d3f3fbe58a59b727468f93e4` ادغام شدند؛ CI runهای `50186802852` و `50187001876` موفق و Gateway recovery/anti-duplicate tests اضافه شدند.
- CI تاریخی: runهای `50169791293` (74 تست)، `50167049729`، PR #55 پس از اصلاح fixture/STATE و PR #57 run `50170438920` (76 تست) موفق شدند؛ خطاهای اولیه PR #55 در همان شاخه رفع شدند.
- Health Monitor چهار Workflow فعال را allowlist می‌کند؛ PR #70 با commit `a0771c10d82c17c56d9aa56593950893d36b1bab`، continue-on-error مرحله سلامت را حذف کرد؛ CI run `50191290645` موفق؛ 7 suite و 90 تست، از جمله 10 تست سلامت، PASS شدند.
- PR #50 به‌علت قدیمی/تکراری بودن و غیرقابل‌ادغام بودن پس از PR #52 بسته شد؛ هیچ محتوایی از آن merge نشد.
- Groq run قبلی `49915590856` با HTTP 403 / Cloudflare 1010 شکست خورد؛ پس از آن Groq no-tools و tool-call/follow-up در runهای `50171456520` و `50172550557` زنده PASS شدند.
- Bale schedule rerun: run `50154115960`، job `154718272593` با نتیجه success؛ Health Monitor برابر PASS، Gateway موفق، و عامل گزارش‌دهی `daily_digest_sent` ثبت کرد.
- آزمون زنده `BALE-E2E-20261218-02` پس از PR #68/#69: run `50189971485` و job `154784490151` هر دو success؛ Health Monitor PASS و Gateway step success؛ `.bale_state.json` با `update_id=62`, `message_id=2054`, `status=completed`, `offset=63` در commit `6e52cd58d2e4c0906f50d147c36f92890e626516` ذخیره شد. آزمون 01 نیز offset 59→60 را ثابت کرده بود. مسیر عادی زنده PASS؛ fault-injection زنده برای interrupted recovery انجام نشده و regression آن فقط در CI (10 تست Gateway) اثبات شده است. artifact این run صفر بود.

- PR #61 با trigger محدود push برای diagnostic ادغام شد؛ PR #62 تا #64 آزمون tool-call/follow-up مصنوعی را اضافه و دو خطای محیط آزمایش را اصلاح کردند.
- Groq live run 50171456520: no-tools کوچک/بزرگ PASS؛ run 50172550557: tool-call/follow-up PASS و tool اجرا نشد. PR #72 با squash در `34598342927be42b6a757dee93a73edb0febceed` ادغام شد؛ probe run `50246827213` به‌علت Z.ai HTTP 429 شکست خورد. PR #73 با squash در `afdd72fb62adbaafd24df2c40691c107ddc0df2a` ادغام شد؛ retry محدود 2/4 ثانیه و CI run `50247072763` با 95 تست PASS؛ probe مجدد `50247473413` پس از retry با `zhipu_NETWORK_ERROR` شکست خورد. PR #74 با squash در `fb3f22903bcf961cd022e0cae12a022532ea817c` ادغام شد و diagnostic را به تغییرات control_center متصل کرد. Z.ai live fallback همچنان OPEN/ناپایدار است؛ هیچ tool اجرا یا dispatch نشد.
- PR #75 و #76 به‌ترتیب با squash در `c0875e18a47a8e4ab9223745081bf9b2d04d800c` و `f37ab7cf972747421c26335278b56048581924c0` ادغام شدند؛ مسیر deterministic audit فقط برای read-only/report/ledger، پنج سند، Health Monitor، Gateway، schedule و ledger را می‌خواند و pre/post ثبت می‌کند؛ Bale workflow کل reports/control_center/ را commit می‌کند؛ save_report read-back + SHA-256 دارد؛ CI runهای `50248032865` (99 تست) و `50248592503` (101 تست) موفق.
- PR #77 با merge `059ca702c77eba528488d88731cf804e0ae46994` Gateway را پیش از credential/network به گیت پنج‌سندی وصل کرد؛ AGENTS.md و Copilot instructions نیز اضافه/همسو شدند؛ CI run `50262806699` با 7 suite/102 تست موفق. PR #79 با merge `db2edacd1687735931656c44ba74a83e74c6ce70` Workflow تشخیصی Groq/Z.ai را پیش از هر provider request به گیت وصل کرد؛ CI run `50263411317` با 7 suite/103 تست موفق؛ push run `50263510795` با preflight PASS، Groq no-tools/tool-call PASS و `ZAI_TOOL_SCHEMA_FALLBACK: PASS` (ابزار اجرا نشد، dispatch نشد). PR #80 با merge `99e981d523b60f5d5bc015a9a072a6bdff827aed` اعتبارسنجی CURRENT_TASK را سخت‌گیر کرد: بخش‌های کار جاری/اقدام بعدی باید یکتا، غیرخالی و غیر-placeholder باشند؛ CI run `50263993876` با 7 suite/107 تست موفق. ممیزی schedule: PAPER run `50232083022` و Bale downstream `50232334935` success؛ آخرین Bale schedule مشاهده‌شده هنوز `50221023235` در 03:57:34Z است، درحالی‌که workflow state=active؛ dispatch دستی `50260111721` در 08:48Z success بود. بنابراین cron لایونِس همچنان OPEN است و dispatch دستی جایگزین آن نیست. Z.ai پس از 429/network error قبلی یک probe زنده موفق داشته؛ پایداری تکرارشونده هنوز اثبات نشده. fault-injection زنده روی state تولیدی انجام نشده؛ بازیابی interrupted در تست‌های ایزوله CI پوشش دارد.

## اقدام‌های بعدی
1. [x] راستی‌آزمایی اجرای مجدد Bale پس از PR #55/#57؛ Health Monitor و عامل گزارش‌دهی هر دو موفق شدند.
2. [x] آزمون زنده Groq no-tools کوچک/بزرگ و tool-call/follow-up با مسیر production؛ هر دو موفق. fallback live نیازمند وقوع خطای Groq است و هنوز اجرا نشده.
3. [x] آزمون زنده عادی Bale پس از PR #68/#69: update_id/message_id/status/offset و Health Monitor با run/job و commit واقعی تطبیق داده شدند؛ مسیر عادی PASS.
4. [ ] تکمیل T1؛ Gainium برای چرخه کامل رد/OPEN، Yahoo Finance فقط cached cross-check، و connector مستقیم venueها هنوز موجود نیست؛ سپس T3 read-only.

## قواعد حیاتی
- PAPER ONLY؛ هیچ معامله واقعی، سفارش، برداشت یا انتقال وجه مجاز نیست.
- پیش از هر اقدام، پنج سند مرجع و شواهد/مجوز همان اقدام را بررسی کن.
- هر اقدام مهم را پیش و پس از اجرا در دفتر اقدامات ثبت کن؛ نتیجه بدون مدرک PASS نیست.
- ابزارمحور و حداقل کدنویسی؛ نصب/import به معنی پذیرش نیست.
- هیچ Secret/API key در چت یا گزارش چاپ نشود؛ Gateway و workflow بله محافظت شوند.
- فقط سبد رژیم جاری فعال باشد؛ در نبود سبد واجد شرایط عدم معامله.
- CI به‌تنهایی اجرای واقعی Bale یا سازگاری API را اثبات نمی‌کند؛ برای Bale باید پاسخ، offset و health/job evidence با هم تطبیق داده شوند. E2E عادی پس از PR #68/#69 PASS است؛ fault-injection زنده برای interrupted recovery انجام نشده و regression آن در CI پوشش دارد. حالت `[READ_ONLY_CONTENT]` ابزارها و ثبت گزارش کنترل‌سنتر را غیرفعال می‌کند و برای اثبات ثبت دفتر مناسب نیست.

## فایل‌های اجباری برای مطالعه
1. `docs/STATE.md`
2. `docs/PLAN.md`
3. `docs/CURRENT_TASK.md`
4. `PROJECT_CONTROL.md`
5. `PROJECT_PLAN.md`
