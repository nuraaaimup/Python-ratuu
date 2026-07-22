import math

radius = float(input("tulis jari-jari tabung:  "))
tinggi = float(input("tulis tinggi tabung:  "))

volume = math.pi * (radius ** 2) * tinggi
print(f"volume tabung adalah {volume:.0f}")