from pandas import DataFrame
import talib.abstract as ta
from freqtrade.strategy import IStrategy


class EmaCrossBenchmark(IStrategy):
    INTERFACE_VERSION = 3

    can_short = True
    timeframe = "4h"
    startup_candle_count = 60
    process_only_new_candles = True

    minimal_roi = {"0": 100.0}
    stoploss = -0.99
    use_exit_signal = True
    trailing_stop = False

    def populate_indicators(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        dataframe["ema_fast"] = ta.EMA(dataframe, timeperiod=20)
        dataframe["ema_slow"] = ta.EMA(dataframe, timeperiod=50)
        dataframe["atr"] = ta.ATR(dataframe, timeperiod=14)
        return dataframe

    def populate_entry_trend(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        dataframe.loc[
            (dataframe["ema_fast"] > dataframe["ema_slow"]) &
            (dataframe["ema_fast"].shift(1) <= dataframe["ema_slow"].shift(1)),
            ["enter_long", "enter_tag"]
        ] = (1, "ema_cross_long")

        dataframe.loc[
            (dataframe["ema_fast"] < dataframe["ema_slow"]) &
            (dataframe["ema_fast"].shift(1) >= dataframe["ema_slow"].shift(1)),
            ["enter_short", "enter_tag"]
        ] = (1, "ema_cross_short")

        return dataframe

    def populate_exit_trend(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        dataframe.loc[
            dataframe["ema_fast"] < dataframe["ema_slow"],
            "exit_long"
        ] = 1

        dataframe.loc[
            dataframe["ema_fast"] > dataframe["ema_slow"],
            "exit_short"
        ] = 1

        return dataframe
