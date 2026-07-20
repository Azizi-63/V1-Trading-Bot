def calculate_rsi(closes, period=14):

    if len(closes) <= period:
        return []

    gains = []
    losses = []

    for i in range(1, len(closes)):

        change = closes[i] - closes[i-1]

        if change > 0:
            gains.append(change)
            losses.append(0)

        else:
            gains.append(0)
            losses.append(abs(change))


    rsi_values = []

    for i in range(period, len(gains)):

        avg_gain = sum(gains[i-period:i]) / period
        avg_loss = sum(losses[i-period:i]) / period

        if avg_loss == 0:
            rsi_values.append(100)
            continue

        rs = avg_gain / avg_loss

        rsi = 100 - (100/(1+rs))

        rsi_values.append(rsi)

    return rsi_values