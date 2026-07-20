def ema_rsi_macd_atr_strategy(df):

    signals = []

    for i in range(len(df)):

        signal = "HOLD"

        # Get current values
        close = df["close"].iloc[i]
        ema = df["ema"].iloc[i]
        rsi = df["rsi"].iloc[i]
        macd = df["macd"].iloc[i]
        macd_signal = df["macd_signal"].iloc[i]
        atr = df["atr"].iloc[i]


        # BUY condition
        if (
            close > ema
            and rsi > 50
            and macd > macd_signal
        ):
            signal = "BUY"


        # SELL condition
        elif (
            close < ema
            and rsi < 50
            and macd < macd_signal
        ):
            signal = "SELL"


        signals.append(signal)


    df["signal"] = signals

    return df