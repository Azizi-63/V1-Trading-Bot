def calculate_atr(close, high, low, period=14):

    if len(close) == 0:
        return []

    true_ranges = []

    for i in range(1, len(close)):

        current_high = high[i]
        current_low = low[i]
        previous_close = close[i-1]

        tr1 = current_high - current_low
        tr2 = abs(current_high - previous_close)
        tr3 = abs(current_low - previous_close)

        true_range = max(tr1, tr2, tr3)

        true_ranges.append(true_range)


    atr_values = []

    for i in range(period, len(true_ranges)+1):

        atr = sum(true_ranges[i-period:i]) / period
        atr_values.append(atr)


    return atr_values