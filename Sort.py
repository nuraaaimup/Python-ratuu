kalimat = input("Tulis Sebuah Kalimat:  ")

kata = kalimat.split()

kata.sort()

print("Berikut kata-kata:")
for urut in kata:
    print(urut)