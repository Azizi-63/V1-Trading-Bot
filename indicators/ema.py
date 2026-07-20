def calculate_ema(values, period=14):

    if len(values) == 0:
        return []

    ema_values = []

    multiplier = 2 / (period + 1)

    ema = values[0]
    ema_values.append(ema)

    for i in range(1, len(values)):

        ema = (values[i] - ema) * multiplier + ema

        ema_values.append(ema)

    return ema_values