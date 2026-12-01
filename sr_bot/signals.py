"""Turn the levels into a simple, readable signal."""


def check_price(price: float, supports, resistances, near_pct: float = 1.5):
    """Describe where the price is compared to the levels.

    Returns a list of messages, for example:
      "NEAR SUPPORT 2450.10 (0.8% away, 3 touches)"
    """
    messages = []

    for lv in supports:
        gap = (price - lv.price) / lv.price * 100
        if gap <= near_pct:
            messages.append(f"NEAR SUPPORT {lv.price} ({gap:.1f}% away, touched {lv.touches}x)")

    for lv in resistances:
        gap = (lv.price - price) / lv.price * 100
        if gap <= near_pct:
            messages.append(f"NEAR RESISTANCE {lv.price} ({gap:.1f}% away, touched {lv.touches}x)")

    return messages or ["NO SIGNAL - price is between levels"]


def check_breakout(prev_close: float, close: float, supports, resistances):
    """Return messages for levels crossed between yesterday and today."""
    messages = []
    for lv in resistances:
        if prev_close < lv.price <= close:
            messages.append(f"BREAKOUT above resistance {lv.price}")
    for lv in supports:
        if prev_close > lv.price >= close:
            messages.append(f"BREAKDOWN below support {lv.price}")
    return messages
