import pandas as pd


def run_backtest(df, initial_balance=50):
    """
    Simple backtesting engine

    df must contain:
    close
    high
    low
    signal
    stop_loss
    take_profit
    """

    balance = initial_balance
    trades = []

    position = None


    for i in range(len(df)):

        candle = df.iloc[i]


        # No open trade
        if position is None:

            if candle["signal"] == "BUY":

                position = {
                    "type": "BUY",
                    "entry": candle["close"],
                    "stop_loss": candle["stop_loss"],
                    "take_profit": candle["take_profit"]
                }


            elif candle["signal"] == "SELL":

                position = {
                    "type": "SELL",
                    "entry": candle["close"],
                    "stop_loss": candle["stop_loss"],
                    "take_profit": candle["take_profit"]
                }


        # Manage open trade
        else:

            # BUY trade
            if position["type"] == "BUY":

                # Stop loss hit
                if candle["low"] <= position["stop_loss"]:

                    profit = position["stop_loss"] - position["entry"]

                    balance += profit

                    trades.append({
                        "type": "BUY",
                        "result": "LOSS",
                        "profit": profit
                    })

                    position = None


                # Take profit hit
                elif candle["high"] >= position["take_profit"]:

                    profit = position["take_profit"] - position["entry"]

                    balance += profit

                    trades.append({
                        "type": "BUY",
                        "result": "WIN",
                        "profit": profit
                    })

                    position = None



            # SELL trade
            elif position["type"] == "SELL":

                # Stop loss hit
                if candle["high"] >= position["stop_loss"]:

                    profit = position["entry"] - position["stop_loss"]

                    balance += profit

                    trades.append({
                        "type": "SELL",
                        "result": "LOSS",
                        "profit": profit
                    })

                    position = None


                # Take profit hit
                elif candle["low"] <= position["take_profit"]:

                    profit = position["entry"] - position["take_profit"]

                    balance += profit

                    trades.append({
                        "type": "SELL",
                        "result": "WIN",
                        "profit": profit
                    })

                    position = None


    results = pd.DataFrame(trades)

    return balance, results