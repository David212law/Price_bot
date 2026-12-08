#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
اسکریپت کامل بک‌تست

این اسکریپت وظیفه زیر را بر عهده دارد:
۱️⃣ داده‌های قیمت‌گذاری (wallex_tmn_all.json) را می‌خواند.
۲️⃣ به رجیستری استراتژی‌های موجود در «research.strategy_bank.registry» متصل می‌شود.
۳️⃣ برای هر استراتژی، سیگنال‌های ورودی/خروجی را تولید کرده و با کتابخانهٔ **vectorbt**
   یک بک‌تست می‌برد.
۴️⃣ کارمزد تراکنش‌ها را ۰٫۰۰۶ (۰٫۶٪) در نظر می‌گیرد.
۵️⃣ نتایج تک‌تک استراتژی‌ها را در فایلی CSV به مسیر
   «research/exports/backtest_results.csv» ذخیره می‌کند.

توجه:
- برای کار صحیح، هر استراتژی باید تابع «generate_signals(df)» داشته باشد
  که دو شی‌ء pandas.Series (entry و exit) را برگرداند.
- اگر استراتژی این متد را نداشته باشد، در این اسکریپت نادیده گرفته می‌شود.
"""

import sys
import pathlib
import json

# ----------------------------------------------------------------------
# Ensure the project root and the script's directory are on PYTHONPATH
# ----------------------------------------------------------------------
# Directory two levels up: scripts/research -> scripts -> project root
PROJECT_ROOT = pathlib.Path(__file__).resolve().parents[2]
# Directory that contains this script (scripts/research)
SCRIPT_DIR = pathlib.Path(__file__).resolve().parent

for p in (PROJECT_ROOT, SCRIPT_DIR):
    if str(p) not in sys.path:
        sys.path.append(str(p))

# ----------------------------------------------------------------------
# Safe imports for external dependencies
# ----------------------------------------------------------------------
try:
    import pandas as pd
except ImportError as e:
    raise ImportError(
        "پانداس (pandas) نصب نشده است. لطفاً با دستور `pip install pandas` آن را نصب کنید."
    ) from e

try:
    import vectorbt as vbt
except ImportError as e:
    raise ImportError(
        "کتابخانه vectorbt نصب نشده است. لطفاً با دستور `pip install vectorbt` آن را نصب کنید."
    ) from e

# مسیرهای ثابت
DATA_PATH = pathlib.Path("data/wallex_tmn_all.json")
EXPORT_PATH = pathlib.Path("research/exports/backtest_results.csv")

# ----------------------------------------------------------------------
# بارگذاری داده‌ها
# ----------------------------------------------------------------------
def load_data() -> pd.DataFrame:
    """
    داده‌های قیمت‌گذاری را از فایل JSON می‌خواند و به DataFrame تبدیل می‌کند.
    انتظار می‌رود که هر رکورد شامل فیلد «timestamp» و «close» (قیمت بسته) باشد.
    """
    with DATA_PATH.open("r", encoding="utf-8") as f:
        raw = json.load(f)

    # تبدیل لیست دیکشنری به DataFrame
    df = pd.DataFrame(raw)

    # تبدیل ستون زمان به datetime و تنظیم به عنوان ایندکس
    if "timestamp" in df.columns:
        df["timestamp"] = pd.to_datetime(df["timestamp"])
        df = df.set_index("timestamp")
    else:
        raise KeyError("ستون 'timestamp' در داده‌ها یافت نشد.")

    # اطمینان از وجود ستون «close»
    if "close" not in df.columns:
        raise KeyError("ستون 'close' در داده‌ها موجود نیست.")
    return df


# ----------------------------------------------------------------------
# اجرای بک‌تست برای تمام استراتژی‌های رجیستری
# ----------------------------------------------------------------------
def run_backtest(df: pd.DataFrame) -> pd.DataFrame:
    """
    برای هر استراتژی موجود در رجیستری، سیگنال‌ها را می‌گیرد و
    بک‌تست را با VectorBT انجام می‌دهد.

    خروجی: DataFrame که شامل آماره‌های کلیدی هر استراتژی است.
    """
    # ایمپورت دینامیک توابع رجیستری استراتژی‌ها
    from research.strategy_bank.registry import get_strategy, list_strategies

    results = []

    # دریافت لیست نام‌های استراتژی‌ها
    strategy_names = list_strategies()
    if not strategy_names:
        raise AttributeError("در رجیستری هیچ استراتژی‌ای ثبت نشده است.")

    for name in strategy_names:
        # دریافت کلاس استراتژی از رجیستری
        strategy_cls = get_strategy(name)
        if strategy_cls is None:
            print(f"استراتژی '{name}' یافت نشد؛ نادیده گرفته می‌شود.")
            continue

        # ساخت نمونه (اگر کلاس باشد)
        if isinstance(strategy_cls, type):
            strategy = strategy_cls()
        else:
            strategy = strategy_cls

        # بررسی وجود متد generate_signals
        if not hasattr(strategy, "generate_signals"):
            print(f"استراتژی «{name}» متد generate_signals ندارد؛ نادیده گرفته شد.")
            continue

        try:
            entry_signal, exit_signal = strategy.generate_signals(df)
        except Exception as e:
            print(f"خطا در تولید سیگنال برای استراتژی «{name}»: {e}")
            continue

        if not isinstance(entry_signal, pd.Series) or not isinstance(exit_signal, pd.Series):
            print(f"سیگنال‌های استراتژی «{name}» از نوع Series نیستند؛ نادیده گرفته شد.")
            continue

        try:
            portfolio = vbt.Portfolio.from_signals(
                close=df["close"],
                entries=entry_signal,
                exits=exit_signal,
                freq="1D",
                fees=0.006,
                slippage=0.0,
                init_cash=10_000,
                cash_sharing=False,
            )
        except Exception as e:
            print(f"خطا در بک‌تست استراتژی «{name}»: {e}")
            continue

        stats = portfolio.stats()
        stats["strategy"] = name
        results.append(stats)

    if not results:
        raise RuntimeError("هیچ استراتژی موفق به اجرای بک‌تست نشد.")
    return pd.DataFrame(results)


# ----------------------------------------------------------------------
# ذخیره نتایج
# ----------------------------------------------------------------------
def save_results(df: pd.DataFrame):
    """
    نتایج را در مسیر EXPORT_PATH ذخیره می‌کند.
    در صورت عدم وجود پوشهٔ مقصد، آن را ایجاد می‌کند.
    """
    EXPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(EXPORT_PATH, index=False, encoding="utf-8-sig")
    print(f"نتایج بک‌تست با موفقیت در «{EXPORT_PATH}» ذخیره شد.")


# ----------------------------------------------------------------------
# نقطهٔ ورود اسکریپت
# ----------------------------------------------------------------------
def main():
    """
    جریان اصلی برنامه:
    1️⃣ بارگذاری داده‌ها
    2️⃣ اجرای بک‌تست
    3️⃣ ذخیره‌سازی خروجی
    """
    print("در حال بارگذاری داده‌های تاریخی...")
    data = load_data()

    print("در حال اجرای بک‌تست برای استراتژی‌های موجود...")
    backtest_df = run_backtest(data)

    print("در حال ذخیره‌سازی نتایج...")
    save_results(backtest_df)


if __name__ == "__main__":
    main()
