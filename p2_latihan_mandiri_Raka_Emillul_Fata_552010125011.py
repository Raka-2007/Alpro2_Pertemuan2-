#Latihan Mandiri

#Memasukkan Nilai (I)
def input_nilai():
    tugas = input_valid("Nilai Tugas: ")
    uts = input_valid("Nilai UTS: ")
    uas = input_valid("Nilai UAS: ")
    return tugas, uts, uas

#Proses (P)
# fungsi validasi input (0 - 100)
def input_valid(pesan):
    while True:
        nilai = float(input(pesan))
        if 0 <= nilai <= 100:
            return nilai
        else:
            print("Nilai harus antara 0 - 100!")

# fungsi hitung nilai akhir
def hitung_nilai(tugas, uts, uas):
    return (0.3 * tugas) + (0.3 * uts) + (0.4 * uas)

# fungsi menentukan grade
def tentukan_grade(nilai):
    if nilai >= 80:
        return "A"
    elif nilai >= 70:
        return "B"
    elif nilai >= 60:
        return "C"
    elif nilai >= 50:
        return "D"
    else:
        return "E"

# fungsi tampilkan hasil (O)
def tampilkan_hasil(nilai, grade):
    print("Nilai akhir:", nilai)
    print("Grade:", grade)

# Program utama
tugas, uts, uas = input_nilai()
nilai_akhir = hitung_nilai(tugas, uts, uas)
grade = tentukan_grade(nilai_akhir)
tampilkan_hasil(nilai_akhir, grade)