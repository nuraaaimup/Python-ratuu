import random
import time

# Definisi Tangga (Naik) dan Ular (Turun)
# Format: {Posisi_Awal: Posisi_Tujuan}
TANGGA = {4: 14, 9: 31, 20: 38, 28: 84, 40: 59, 51: 67, 63: 81, 71: 91}
ULAR = {17: 7, 54: 34, 62: 19, 64: 60, 87: 24, 93: 73, 95: 75, 99: 78}

def lempar_dadu():
    return random.randint(1, 6)

def cek_posisi(posisi):
    if posisi in TANGGA:
        print(f"  -- Yippee! Ketemu tangga di {posisi}. Naik ke {TANGGA[posisi]}!")
        return TANGGA[posisi]
    elif posisi in ULAR:
        print(f"  -- Oh no! Digigit ular di {posisi}. Turun ke {ULAR[posisi]}!")
        return ULAR[posisi]
    return posisi

def main():
    print("=== SELAMAT DATANG DI GAME ULAR TANGGA PYTHON ===")
    nama_p1 = input("Masukkan nama Pemain 1: ")
    nama_p2 = input("Masukkan nama Pemain 2: ")
    
    posisi = {nama_p1: 0, nama_p2: 0}
    giliran = nama_p1

    while True:
        input(f"\n[{giliran}] Tekan Enter untuk lempar dadu...")
        dadu = lempar_dadu()
        print(f"  Hasil dadu: {dadu}")
        
        # Update posisi
        posisi_baru = posisi[giliran] + dadu
        
        if posisi_baru > 100:
            print(f"  Posisi melebihi 100! Tetap di {posisi[giliran]}.")
        else:
            posisi[giliran] = posisi_baru
            posisi[giliran] = cek_posisi(posisi[giliran])
            print(f"  {giliran} sekarang berada di angka: {posisi[giliran]}")

        # Cek Pemenang
        if posisi[giliran] == 100:
            print(f"\nSelamat! {giliran} MENANG! 🎉")
            break
        
        # Ganti giliran
        giliran = nama_p2 if giliran == nama_p1 else nama_p1
        time.sleep(0.5)

if __name__ == "__main__":
    main()