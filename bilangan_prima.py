def cek_prima(Angka):
    if Angka > 1:
        for i in range(2, int(Angka**0.5) + 1):
            if Angka % i == 0:
                return False
            return True
        return False
    
Angka = int(input("Masukkan sebuah angka:  "))
if cek_prima(Angka):
    print(f"{Angka} adalah bilangan prima.")
else:
    print(f"{Angka} bukan bilangan prima.")