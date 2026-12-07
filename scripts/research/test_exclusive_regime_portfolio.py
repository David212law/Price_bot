import importlib.util
import unittest
from pathlib import Path

path=Path("scripts/research/exclusive_regime_portfolio.py")
spec=importlib.util.spec_from_file_location("exclusive_engine",path)
engine=importlib.util.module_from_spec(spec)
spec.loader.exec_module(engine)
live_spec=importlib.util.spec_from_file_location("live_paper",Path("scripts/research/live_paper_bot.py"))
live=importlib.util.module_from_spec(live_spec)
live_spec.loader.exec_module(live)

class ExclusiveRegimeTests(unittest.TestCase):
    def setUp(self):
        self.data=[{"t":i*14400000,"o":100.0,"h":101.0,"l":99.0,"c":100.0+i,"v":1.0} for i in range(6)]

    def test_regime_change_forces_close_before_transition(self):
        labels={self.data[i]["t"]:("TREND_UP" if i<3 else "TRANSITION") for i in range(6)}
        event={"entry_t":self.data[0]["t"],"exit_t":self.data[5]["t"],"side":"LONG","entry_price":100.0,"exit_price":105.0}
        result=engine.regime_events([event],self.data,labels,"TREND_UP")
        self.assertEqual(len(result),1)
        self.assertEqual(result[0]["exit_i"],2)
        self.assertEqual(result[0]["exit_price"],self.data[2]["c"])

    def test_hard_stop_precedes_take_profit_if_both_touch(self):
        data=[dict(x) for x in self.data]
        data[1]["l"]=97.0
        data[1]["h"]=105.0
        event={"entry_i":0,"exit_i":3,"entry_t":0,"exit_t":3*14400000,
               "entry_price":100.0,"exit_price":103.0,"side":"LONG","regime":"TREND_UP"}
        result=engine.apply_protection([event],data)
        self.assertEqual(result[0]["exit_reason"],"PORTFOLIO_STOP")
        self.assertAlmostEqual(result[0]["exit_price"],98.0)

    def test_only_one_position_can_be_open_at_a_time(self):
        events=[
            {"entry_i":1,"exit_i":4,"variant":"A"},
            {"entry_i":3,"exit_i":5,"variant":"B"},
            {"entry_i":5,"exit_i":6,"variant":"C"},
        ]
        result=engine.single_position_filter(events)
        self.assertEqual([x["variant"] for x in result],["A","C"])

    def test_same_bar_reentry_is_not_allowed(self):
        events=[
            {"entry_i":1,"exit_i":3,"variant":"A"},
            {"entry_i":3,"exit_i":4,"variant":"B"},
        ]
        self.assertEqual(len(engine.single_position_filter(events)),1)

    def test_funding_interval_uses_open_closed_timestamp_bounds(self):
        rates=[
            {"t":10,"rate":0.1},
            {"t":20,"rate":0.2},
            {"t":30,"rate":0.3},
            {"t":40,"rate":0.4},
        ]
        event={"entry_t":10,"exit_t":30,"side":"SHORT"}
        self.assertAlmostEqual(engine.funding_between(event,rates,"aster"),-0.5)
        event["side"]="LONG"
        self.assertAlmostEqual(engine.funding_between(event,rates,"aster"),0.5)

    def test_open_trade_only_pays_entry_cost_until_closed(self):
        event={
            "entry_price":100.0,"exit_price":101.0,"side":"LONG",
            "entry_t":1,"exit_t":2,"open":True,
        }
        open_return=engine.trade_return(event,"aster",[],1.0)
        closed_return=engine.trade_return({**event,"open":False},"aster",[],1.0)
        self.assertGreater(open_return,closed_return)
        self.assertAlmostEqual(open_return,0.01-(0.0006+0.00025))

    def test_live_hard_stop_precedes_take_profit(self):
        pos={"side":"LONG","stop":98.0,"take":104.0}
        candle=[0,100.0,105.0,97.0,101.0,1.0]
        self.assertEqual(live.protective_exit(pos,candle),(98.0,"PORTFOLIO_STOP"))

    def test_daily_timeframe_is_not_misclassified_as_a_gap(self):
        rows=[]
        price=100.0
        for i in range(180):
            price*=1.004 if i<100 else 0.996
            ts=i*86400000
            rows.append({"t":ts,"o":price,"h":price*1.003,"l":price*0.997,"c":price,"v":100.0})
        labels=engine.classify_regimes(rows)
        self.assertGreater(len(labels),80)
        self.assertGreater(sum(x!="TRANSITION" for x in labels.values()),50)

    def test_live_and_backtest_regime_state_machines_match(self):
        rows=[]
        price=100.0
        for i in range(140):
            price*=1.001 if i<100 else 0.999
            ts=i*14400000
            rows.append([ts,price,price*1.002,price*0.998,price,10.0])
        engine_rows=[{"t":x[0],"o":x[1],"h":x[2],"l":x[3],"c":x[4],"v":x[5]} for x in rows]
        labels=engine.classify_regimes(engine_rows)
        expected=labels.get(rows[-1][0],"TRANSITION")
        self.assertEqual(live.current_regime(rows),expected)
        self.assertGreater(sum(x=="TREND_UP" for x in labels.values()),0)
        self.assertGreater(sum(x=="TREND_DOWN" for x in labels.values()),0)
        changed=[dict(x) for x in engine_rows]
        changed[-1]["c"]*=1.25
        changed[-1]["h"]*=1.25
        changed[-1]["l"]*=1.25
        later=engine.classify_regimes(changed)
        for ts in [x["t"] for x in engine_rows[:-1] if x["t"] in labels]:
            self.assertEqual(labels[ts],later[ts])

if __name__=="__main__":
    unittest.main(verbosity=2)
