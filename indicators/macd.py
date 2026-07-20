from indicators.ema import calculate_ema

def calculate_macd(close, fast_period=12, slow_period=26, signal_period=9):

    if len(close) == 0:
        return [], [], []


    fast_ema = calculate_ema(close, fast_period)

    slow_ema = calculate_ema(close, slow_period)


    macd_line = []

    for i in range(len(close)):
        macd_line.append(
            fast_ema[i] - slow_ema[i]
        )


    signal_line = calculate_ema(
        macd_line,
        signal_period
    )


    histogram = []

    for i in range(len(signal_line)):
        histogram.append(
            macd_line[i] - signal_line[i]
        )


    return macd_line, signal_line, histogram