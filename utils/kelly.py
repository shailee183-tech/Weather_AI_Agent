def calculate_kelly(confidence: int):

    # Convert confidence to probability
    p = confidence / 100

    # Probability of losing
    q = 1 - p

    # Assume even odds
    b = 1

    kelly = (b * p - q) / b

    # Never recommend a negative investment
    if kelly < 0:
        kelly = 0

    return round(kelly, 2)