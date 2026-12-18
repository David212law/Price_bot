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
- CI run `50169791293` روی head کد/سند `bda95ab4e87301e013c713e85f37ea60d8abb7b9` موفق؛ شش suite و 74 تست موفق.
- CI PR #55 دو بار شکست خورد و مانع پنهان را آشکار کرد: fixture قدیمی و سپس نشانگر مفقود در STATE؛ هر دو اصلاح شدند و run نهایی موفق است.
- CI PR #57: run `50170438920`، head `ee5e7defda43b5473de0238dae0b008394237daf` موفق؛ شش suite و 76 تست موفق.
- CI run `50167049729` روی head `602c57e7c7f142b821412222d18624fe9026db86` موفق؛ compile و همه تست‌های workflow موفق.
- Health Monitor چهار Workflow فعال را allowlist می‌کند؛ PR #70 با commit `a0771c10d82c17c56d9aa56593950893d36b1bab`، continue-on-error مرحله سلامت را حذف کرد؛ CI run `50191290645` موفق؛ 7 suite و 90 تست، از جمله 10 تست سلامت، PASS شدند.
- PR #50 به‌علت قدیمی/تکراری بودن و غیرقابل‌ادغام بودن پس از PR #52 بسته شد؛ هیچ محتوایی از آن merge نشد.
- Groq run قبلی `49915590856` با HTTP 403 / Cloudflare 1010 شکست خورد؛ پس از آن Groq no-tools و tool-call/follow-up در runهای `50171456520` و `50172550557` زنده PASS شدند.
- Bale schedule rerun: run `50154115960`، job `154718272593` با نتیجه success؛ Health Monitor برابر PASS، Gateway موفق، و عامل گزارش‌دهی `daily_digest_sent` ثبت کرد.
- آزمون زنده `BALE-E2E-20261218-02` پس از PR #68/#69: run `50189971485` و job `154784490151` هر دو success؛ Health Monitor PASS و Gateway step success؛ `.bale_state.json` با `update_id=62`, `message_id=2054`, `status=completed`, `offset=63` در commit `6e52cd58d2e4c0906f50d147c36f92890e626516` ذخیره شد. آزمون 01 نیز offset 59→60 را ثابت کرده بود. مسیر عادی زنده PASS؛ fault-injection زنده برای interrupted recovery انجام نشده و regression آن فقط در CI (10 تست Gateway) اثبات شده است. artifact این run صفر بود.

- PR #61 با trigger محدود push برای diagnostic ادغام شد؛ PR #62 تا #64 آزمون tool-call/follow-up مصنوعی را اضافه و دو خطای محیط آزمایش را اصلاح کردند.
- Groq live run 50171456520: no-tools کوچک/بزرگ PASS؛ run 50172550557: tool-call/follow-up PASS و tool اجرا نشد. PR #72 با squash در `34598342927be42b6a757dee93a73edb0febceed` ادغام شد؛ probe run `50246827213` به‌علت Z.ai HTTP 429 شکست خورد. PR #73 با squash در `afdd72fb62adbaafd24df2c40691c107ddc0df2a` ادغام شد؛ retry محدود 2/4 ثانیه و CI run `50247072763` با 95 تست PASS؛ probe مجدد `50247473413` پس از retry با `zhipu_NETWORK_ERROR` شکست خورد. PR #74 با squash در `fb3f22903bcf961cd022e0cae12a022532ea817c` ادغام شد و diagnostic را به تغییرات control_center متصل کرد. Z.ai live fallback همچنان OPEN/ناپایدار است؛ هیچ tool اجرا یا dispatch نشد.
- CI PR #61 تا #64 به‌ترتیب 77، 77، 78 و 78 تست موفق؛ fallback live فعال نشد چون Groq موفق بود. در Actions، Nabeghe key موجود نیست و Z.ai پیکربندی شده است.
- PR #75 با squash در `c0875e18a47a8e4ab9223745081bf9b2d04d800c` ادغام شد؛ مسیر deterministic read-only audit/report فقط برای درخواست‌های هم‌زمان read-only/report/ledger، پنج سند، Health Monitor، Gateway، آخرین schedule run و ledger را می‌خواند؛ pre/post action ثبت می‌کند؛ CI run `50248032865` با 99 تست PASS.
- PR #76 با squash در `f37ab7cf972747421c26335278b56048581924c0` ادغام شد؛ Bale workflow اکنون کل `reports/control_center/` را stage می‌کند و save_report فایل را read-back و SHA-256/char count ثبت می‌کند؛ CI run `50248592503` با 101 تست PASS.
- مسیر deterministic audit و persistence در main read-back شدند؛ هنوز E2E واقعی پس از ادغام اجرا نشده، چون نیازمند پیام عادی ورودی Bale است؛ `[READ_ONLY_CONTENT]` این مسیر را عمداً دور می‌زند. Z.ai fallback به‌علت network instability همچنان OPEN است.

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
