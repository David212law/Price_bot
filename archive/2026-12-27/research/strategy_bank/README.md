# Research Strategy Bank

این بانک تحقیقاتی و غیرعملیاتی است؛ موتور PAPER اصلی از `recovered_strategies/library/registry.py` استفاده می‌کند.

- منابع اصلی استراتژی و داده‌ها حفظ می‌شوند.
- خروجی‌های حجیم `manifest.json` و `catalog.json` در مخزن commit نمی‌شوند؛ با اجرای `python scripts/research/build_strategy_bank.py` در محیط تحقیقاتی بازتولید می‌شوند.
- خروجی‌های CSV/JSON در `research/exports/` نیز فقط هنگام اجرای ابزارهای پژوهشی تولید می‌شوند و در Git نگهداری نمی‌شوند.
- این بانک به Production متصل نیست و هیچ خروجی آن به‌تنهایی اثبات سودآوری یا قابلیت اجرای واقعی نیست.
- `registry.py` رابط آزمایشی مستقل است؛ رجیستری اصلی موتور PAPER در `recovered_strategies/library/registry.py` قرار دارد.
