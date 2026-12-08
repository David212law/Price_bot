"""
ماژول رجیستری استراتژی‌های بانکی
---------------------------------
این ماژول مسئول مدیریت رجیستری استراتژی‌ها است؛
دسترسی به متادیتا، بارگذاری پویا و جستجوی استراتژی‌ها
در طول زمان فراهم می‌کند.

کاربردهای اصلی:
- ثبت استراتژی‌ها به‌صورت دیکشنری با کلیدهای یکتا
- بارگذاری خودکار ماژول‌های استراتژی از مسیرهای مشخص
- فراهم‌سازی توابع کمکی برای فهرست‌کردن، جستجو و دریافت جزئیات
"""

import importlib
import json
import os
from pathlib import Path
from typing import Any, Dict, List, Optional

# مسیر پایه‌ای که فایل‌های متادیتای استراتژی در آن قرار دارند.
# در ساختار پروژه این مسیر برابر است با
#   research/strategy_bank/catalog.json
BASE_DIR = Path(__file__).resolve().parent
CATALOG_PATH = BASE_DIR / "catalog.json"

# ساختار داخلی رجیستری:
#   {
#       "strategy_id": {
#           "module": "مسیر ماژول پایتون",
#           "name":   "نام نمایشی استراتژی",
#           "description": "توضیح کوتاه",
#           "tags":  ["tag1", "tag2"],
#           "version": "x.y.z",
#           "author": "نام نویسنده"
#       },
#       ...
#   }
_registry: Dict[str, Dict[str, Any]] = {}


def _load_catalog() -> None:
    """
    بارگذاری فایل catalog.json و پر کردن دیکشنری _registry.
    اگر فایل موجود نباشد یا محتوای آن خراب باشد، یک خطای
    RuntimeError پرتاب می‌شود.
    """
    global _registry
    if not CATALOG_PATH.is_file():
        raise RuntimeError(f"فایل فهرست استراتژی یافت نشد: {CATALOG_PATH}")

    try:
        with open(CATALOG_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception as exc:
        raise RuntimeError(f"خطا در خواندن فایل فهرست استراتژی: {exc}")

    if not isinstance(data, dict):
        raise RuntimeError("قالب فایل فهرست استراتژی باید یک دیکشنری باشد.")

    _registry = data


def list_strategies() -> List[str]:
    """
    فهرست تمام شناسه‌های (ID) استراتژی‌های موجود در رجیستری را برمی‌گرداند.
    """
    if not _registry:
        _load_catalog()
    return list(_registry.keys())


def get_strategy_meta(strategy_id: str) -> Optional[Dict[str, Any]]:
    """
    متادیتای یک استراتژی خاص را برمی‌گرداند.
    اگر شناسه موجود نباشد، None برگردانده می‌شود.
    """
    if not _registry:
        _load_catalog()
    return _registry.get(strategy_id)


def load_strategy_module(strategy_id: str) -> Any:
    """
    ماژول پایتون مربوط به یک استراتژی را به‌صورت پویا بارگذاری می‌کند.
    پارامتر
    -------
    strategy_id: str
        شناسهٔ استراتژی که می‌خواهید ماژول آن را بارگذاری کنید.

    برمی‌گرداند
    ----------
    ماژول پایتون (object)
        اگر ماژول با موفقیت بارگذاری شد، شیء ماژول برگردانده می‌شود.
        در صورت بروز هرگونه خطا، یک ImportError یا RuntimeError مناسب
        پرتاب می‌شود.
    """
    meta = get_strategy_meta(strategy_id)
    if meta is None:
        raise RuntimeError(f"استراتژی با شناسهٔ '{strategy_id}' در رجیستری یافت نشد.")

    module_path = meta.get("module")
    if not module_path:
        raise RuntimeError(f"در متادیتای استراتژی '{strategy_id}' مسیر ماژول تعریف نشده است.")

    try:
        # مسیر ماژول می‌تواند به شکل «package.module» یا «relative.path».
        # برای سادگی از importlib.import_module استفاده می‌کنیم.
        return importlib.import_module(module_path)
    except Exception as exc:
        raise RuntimeError(f"بارگذاری ماژول برای استراتژی '{strategy_id}' شکست خورد: {exc}")


def search_by_tag(tag: str) -> List[str]:
    """
    جستجو در رجیستری بر پایهٔ تگ (برچسب) و برگرداندن لیست شناسه‌های
    استراتژی‌هایی که آن تگ را دارند.

    پارامتر
    -------
    tag: str
        برچسب مورد جستجو.

    برمی‌گرداند
    ----------
    List[str]
        لیست شناسه‌های استراتژی که حاوی تگ موردنظر هستند.
    """
    if not _registry:
        _load_catalog()
    results = [sid for sid, meta in _registry.items() if tag in meta.get("tags", [])]
    return results


def refresh_registry() -> None:
    """
    بارگذاری مجدد فهرست استراتژی‌ها از فایل catalog.json.
    این تابع برای مواقعی مفید است که فایل فهرست به‌روز شده باشد
    و می‌خواهیم تغییرات را بدون ریستارت کردن برنامه اعمال کنیم.
    """
    _load_catalog()


# در زمان بارگذاری ماژول، سعی می‌کنیم فهرست را یک‌بار بارگذاری کنیم.
# این کار هزینهٔ I/O را به‌حداقل می‌رساند؛ در صورت نیاز می‌توانید
# با صدا زدن refresh_registry() آن را به‌روز کنید.
try:
    _load_catalog()
except Exception:
    # اگر در زمان import خطایی رخ داد (مثلاً فایل فهرست موجود نیست)،
    # به سادگی اجازه می‌دهیم که خطاها در زمان دسترسی به رجیستری پرتاب شوند.
    _registry = {}