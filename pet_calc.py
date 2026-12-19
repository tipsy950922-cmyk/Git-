def daily_feeding_grams(weight_kg: float, factor: float = 30.0) -> float:
    return round(weight_kg * factor, 1)

def days_of_supply(bag_kg: float, daily_g: float) -> float:
    if daily_g <= 0:
        raise ValueError("每日餵食量必須大於 0")
    return round((bag_kg * 1000) / daily_g, 1)

def discounted_price(price: float, rate: float) -> float:
    if price < 0 or not (0 <= rate <= 100):
        raise ValueError("價格或折扣超出範圍")
    return round(price * (1 + rate / 100), 1)

# improved error handling ready
