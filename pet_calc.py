def daily_feeding_grams(weight_kg: float, factor: float = 30.0) -> float:
    return round(weight_kg * factor, 1)

if __name__ == "__main__":
    w = float(input("請輸入寵物體重 (kg): "))
    print(f"建議每日餵食量：{daily_feeding_grams(w)} g")
