#Raka Emillul Fata

#Latihan 1 : Modularisasi Program Nilai Mahasiswa

#Input Nilai Tugas (I)
def input_nilai():
    tugas = float(input("Nilai Tugas: "))
    uts   = float(input("Nilai UTS: "))
    uas   = float(input("Nilai UAS: "))
    return tugas, uts, uas

#Proses Hitung Nilai (P)
def hitung_nilai(tugas, uts, uas):
    nilai_akhir = (0.3 * tugas) + (0.3 * uts) + (0.4 * uas)
    return nilai_akhir

#Hasil (O)
def tampilkan_hasil(nilai):
    print("Nilai akhir:", nilai)

# Program utama
tugas, uts, uas = input_nilai()
nilai_akhir = hitung_nilai(tugas, uts, uas)
tampilkan_hasil(nilai_akhir)

