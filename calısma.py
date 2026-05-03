#0-90 derece arasındaki açıları 0.5 derece arayla Sin Cos Tan değerlerini gösterecek tablo tasarlayın.
import math
print("Açı (°) | Sinüs | Kosinüs | Tanjant")
for angle in range(0, 91, 1):
    if angle % 0.5 == 0:
        radians = math.radians(angle)
        sin_value = math.sin(radians)
        cos_value = math.cos(radians)
        tan_value = math.tan(radians) if cos_value != 0 else "Tan tanımsız"
        print(f"{angle:8} | {sin_value:.4f} | {cos_value:.4f} | {tan_value}")
        