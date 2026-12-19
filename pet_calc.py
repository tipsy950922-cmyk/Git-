def daily_feeding_grams(weight_kg: float, factor: float = 30.0) -> float:
    return round(weight_kg * factor, 1)

def days_of_supply(bag_kg: float, daily_g: float) -> float:
    if daily_g <= 0:
        raise ValueError("每日餵食量必須大於 0")
    return round((bag_kg * 1000) / daily_g, 1)

if __name__ == "__main__":
    print("1. 每日餵食量  2. 飼料可吃天數")
    c = input("請選擇 (1/2): ").strip()
    if c == "1":
        print(daily_feeding_grams(float(input("體重 kg: "))))
    elif c == "2":
        print(days_of_supply(float(input("飼料 kg: ")), float(input("每日 g: "))))
