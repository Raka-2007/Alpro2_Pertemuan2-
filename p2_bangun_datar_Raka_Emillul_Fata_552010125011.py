#Raka Emillul Fata
#Latihan 2 : Modularisasi Program Bangun Datar

import math

#Rumus untuk menghitung (P)
# fungsi menghitung luas persegi
def luas_persegi(sisi):
    return sisi * sisi

# fungsi menghitung luas persegi panjang
def luas_persegi_panjang(panjang, lebar):
    return panjang * lebar

# fungsi menghitung luas lingkaran
def luas_lingkaran(jari):
    return math.pi * jari * jari

#Pilihan (I)
# menu pilihan
print("=== MENU HITUNG LUAS ===")
print("1. Persegi")
print("2. Persegi Panjang")
print("3. Lingkaran")

pilih = int(input("Pilih menu: "))

#Hasil Hitungan (O)
if pilih == 1:
    s = float(input("Masukkan sisi: "))
    print("Luas Persegi:", luas_persegi(s))

elif pilih == 2:
    p = float(input("Masukkan panjang: "))
    l = float(input("Masukkan lebar: "))
    print("Luas Persegi Panjang:", luas_persegi_panjang(p, l))

elif pilih == 3:
    r = float(input("Masukkan jari-jari: "))
    print("Luas Lingkaran:", luas_lingkaran(r))

else:
    print("Pilihan tidak valid")