def calculate_position_size(balance, risk_percent, entry_price, stop_loss):
    """
    Calculate position size based on account risk

    balance: account balance
    risk_percent: risk per trade (example 0.02 = 2%)
    entry_price: trade entry
    stop_loss: stop loss price
    """

    # Money we can lose
    risk_amount = balance * risk_percent

    # Distance between entry and stop loss
    stop_distance = abs(entry_price - stop_loss)

    # Avoid division by zero
    if stop_distance == 0:
        return 0

    # Position size
    position_size = risk_amount / stop_distance

    return position_size



def calculate_stop_loss(entry_price, atr, multiplier=2, direction="BUY"):
    """
    ATR based stop loss
    """

    if direction == "BUY":
        stop_loss = entry_price - (atr * multiplier)

    else:
        stop_loss = entry_price + (atr * multiplier)

    return stop_loss



def calculate_take_profit(entry_price, atr, multiplier=4, direction="BUY"):
    """
    ATR based take profit
    """

    if direction == "BUY":
        take_profit = entry_price + (atr * multiplier)

    else:
        take_profit = entry_price - (atr * multiplier)

    return take_profit