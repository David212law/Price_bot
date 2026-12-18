# کار جاری Price_bot

## کار جاری
- عنوان: مسیر deterministic read-only audit/report و persistence گزارش در main ادغام و CI شده‌اند؛ اقدام جاری، تأیید E2E واقعی در اولین پیام عادی بعدی Bale و read-back گزارش/ledger است. Z.ai با وجود retry محدود هنوز در probe زنده network error می‌دهد و جداگانه OPEN می‌ماند.
- PR #55 ادغام شد: import عامل گزارش‌دهی و نشانگر دقیق PAPER-only در STATE اصلاح شدند؛ CI run 50169791293، شش suite و 74 تست موفق.
- PR #57 ادغام شد: خطای Groq HTTP 400 با hint=tool_choice_conflict به مسیر fallback هدایت می‌شود؛ CI run 50170438920، شش suite و 76 تست موفق.
- PR #61 ادغام شد: diagnostic با push محدود به تغییر فایل خودش اجرا می‌شود؛ CI run 50171381338، شش suite و 77 تست موفق.
- PR #62 تا #64 ادغام شدند: synthetic tool-call/follow-up از مسیر production call_groq؛ اصلاح import و checkout آزمایش؛ CI runهای 50171842022، 50172185740 و 50172454377 به‌ترتیب 77، 78 و 78 تست موفق.
- Groq no-tools live run 50171456520: small=87 bytes و large=30,088 bytes، هر دو HTTP 200 / PASS؛ artifact 17171715228.
- Groq tool-call live run 50172550557، job 154724127802: TOOL_CALL_PROBE PASS؛ FIRST_PROVIDER=groq و FOLLOWUP_PROVIDER=groq؛ TOOL_EXECUTED=false؛ artifact 17170981752.
- دو اجرای آزمایشی پیشین (50171936567 و 50172303626) پیش از ارسال tool-call API به‌علت import/checkout ناقص متوقف شدند؛ PR #63/#64 اصلاح کردند؛ run نهایی موفق است.
- fallback live در این آزمون فعال نشد چون Groq موفق بود. تست‌های mock در PR #57 مسیر Nabeghe و Z.ai را ثابت کردند؛ در GitHub Actions مقدار NABEGHE_API_KEY خالی و ZHIPU_API_KEY پیکربندی شده است؛ مقدار secret چاپ نشده.
- Bale rerun قبلی run 50154115960، job 154718272593 موفق بود؛ offset آن اجرا 59 باقی ماند.
- آزمون واقعی BALE-E2E-20261218-01: Bale پاسخ دارای شناسه را برگرداند؛ commit 51039da5f2b466ed5360526b1c6c8a04c36d19d4 در 22:41:18Z offset را 59→60 کرد؛ health_state در 22:41:13Z برابر PASS و problems=[] بود. دریافت update و اجرای Gateway با شواهد مستقل تأیید شد؛ update_id/message_id در artifact ثبت نشده، پس تطبیق قطعی همان update با شناسه آزمون OPEN است.
- ایمنی: هیچ Secret خوانده/چاپ نشده؛ Gateway/poller و workflow معاملاتی تغییر نکردند؛ هیچ PAPER، سفارش یا عملیات صرافی اجرا نشد.

## کار تکمیل‌شده
- PR #70 با squash در `a0771c10d82c17c56d9aa56593950893d36b1bab` ادغام شد؛ CI run `50191290645` موفق؛ 7 suite و 90 تست PASS؛ `continue-on-error` حذف و regression test ترتیب/توقف امن اضافه شد.
- آزمون زنده `BALE-E2E-20261218-02`: run `50189971485` و job `154784490151` موفق؛ Health Monitor PASS؛ update_id=62، message_id=2054، status=completed، offset=63 در commit `6e52cd58d2e4c0906f50d147c36f92890e626516` ثبت شد.
- PR #68 با squash در `41401014346b360fa4135d9ad8e42ce19cf01db0` ادغام شد؛ CI run `50186802852` موفق؛ 9 تست اختصاصی Gateway: offset، state خراب، نوشتن اتمیک، شکست ارسال، timeout و عدم اجرای دوباره.
- PR #69 با squash در `d61d1fd4f18f9054d3f3fbe58a59b727468f93e4` ادغام شد؛ CI run `50187001876` موفق؛ 10 تست اختصاصی Gateway؛ بازیابی صف جدید پس از interrupted قبلی نیز پوشش داده شد.
- PR #67 با squash در `5db0a32119a250fa0e425661fc148dd2d6d83c46` ادغام شد؛ CI run `50186359725` موفق؛ مجموع پنج سند 201,993 و سقف source-read برابر 250,000؛ سقف prompt مدل 20,000/هدف 18,000 بدون تغییر.
- ممیزی تکمیلی T1: Plugin Directory connector مستقیم برای چهار venue/Gainium/Activepieces ارائه نکرد؛ Yahoo Finance موجود فقط داده cached/تاخیری می‌دهد؛ Gainium به‌دلیل پوشش ناقص، zero MCP backtest credits در Free و ابهام Aster beta/paper رد/OPEN شد؛ Tradoor paper فقط Binance است. جزئیات در docs/INDEPENDENT_TOOLS_AUDIT_2026-12-12.md بخش 11 و ACT-20261218-009.
- PR #66 با squash ادغام شد: b432b65dfe4a8a9f758745946651c99e6b229528؛ STATE/PLAN/CURRENT_TASK و action ledger با شواهد Bale و قواعد READ_ONLY_CONTENT همگام شدند.
- Health Monitor و عامل گزارش‌دهی Bale پس از PR #52/#55 در rerun واقعی PASS شدند.
- Groq no-tools کوچک/بزرگ و tool-call/follow-up مصنوعی از مسیر تابع production هر دو live PASS شدند.
- PR #71 ادغام شد: `04099f0c19f33b7575815fb412b4870c6f89b1eb`؛ fallback محدود schema read-only فقط در درخواست اولیه فعال است. PR #72/#73/#74 نیز ادغام شدند؛ Z.ai probe در runهای 50246827213 و 50247473413 به‌ترتیب HTTP 429 و network error داد و live fallback OPEN است.
- PR #75 ادغام شد: `c0875e18a47a8e4ab9223745081bf9b2d04d800c`؛ deterministic audit بدون LLM/tool-call برای read-only report+ledger؛ CI 50248032865، 99 تست PASS.
- PR #76 ادغام شد: `f37ab7cf972747421c26335278b56048581924c0`؛ workflow اکنون گزارش‌های Markdown را همراه ledger commit می‌کند؛ save_report read-back + SHA-256؛ CI 50248592503، 101 تست PASS.

## موارد باز
1. در اولین پیام عادی بعدی که از Bale دریافت می‌شود، مسیر deterministic audit را تأیید کن؛ سپس REPORT_PATH، REPORT_SHA256، فایل Markdown و آخرین شناسه ledger را از main read-back کن؛ بدون PAPER/سفارش.
2. Z.ai network error را جداگانه OPEN نگه دار؛ retry نامحدود یا fallback به schemaهای نوشتنی ممنوع.
3. اجرای زمان‌بندی‌شده production پس از PR #70 را با conclusion/job و Health Monitor بازخوانی کن؛ بدون پیام آزمایشی یا PAPER.
4. ادامه T1: جست‌وجوی ابزار مستقل برای strategy discovery/regime/validation/portfolio-risk و تعیین مسیر HTTP/MCP read-only. T3 تا وقتی connector یا HTTP client قابل اجرا وجود ندارد شروع نمی‌شود.

## اقدام بعدی
در اولین پیام عادی بعدی Bale، مسیر deterministic audit را اجرا و ذخیره گزارش/دفتر را از main تأیید کن؛ Z.ai live fallback تا رفع network instability باز می‌ماند؛ سپس ادامه T1 برای یافتن ابزارهای مستقل واجد شرایط در strategy discovery، regime detection، statistical validation، portfolio/risk و execution simulation؛ T3 فقط از مسیر HTTP/MCP read-only واقعی. وضعیت Bale: اصلاحات PR #67 تا #70 و آزمون زنده مسیر عادی PASS شده‌اند؛ بازیابی interrupted با regression/CI پوشش داده شده و fault-injection زنده روی poller عملیاتی انجام نمی‌شود؛ اجرای schedule پس از PR #70 هنوز باید بررسی شود. حالت READ_ONLY_CONTENT برای تأیید ثبت دفتر/گزارش کافی نیست.