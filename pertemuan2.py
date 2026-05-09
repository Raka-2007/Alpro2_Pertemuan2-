#Fungsi luas persegi
def luas_persegi(sisi):
    return sisi * sisi

#Fungsi luas persegi panjang
def luas_persegi_panjang(panjang, lebar):
    return panjang * lebar

#Fungsi luas lingkaran
def luas_lingkaran(r):
    return 3.14 * r * r


#Input Program Sisi Bangun datar
def main():
    print("=== Hitung Luas Bangun Datar ===")

    #Persegi
    print("==PERSEGI==")
    sisi = int(input("Masukkan sisi persegi: "))
    print("Luas persegi =", luas_persegi(sisi))

    #Persegi Panjang
    print("==PERSEGI PANJANG==")
    panjang = int(input("\nMasukkan panjang: "))
    lebar = int(input("Masukkan lebar: "))
    print("Luas persegi panjang =", luas_persegi_panjang(panjang, lebar))

    #Lingkaran
    print("==LINGKARAN==")
    r = int(input("\nMasukkan jari-jari: "))
    print("Luas lingkaran =", luas_lingkaran(r))

 
#Menjalankan program
main()