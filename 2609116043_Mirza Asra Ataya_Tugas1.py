import os
os.system("cls")

data_barang = [
    ["L001", "Tumbler", "Hilang"],
    ["L002", "Dompet", "Ditemukan"],
    ["L003", "Buku", "Hilang"]
]

def tampilkan_barang():
    print("\nDAFTAR LAPORAN")
    print("{:<8} {:<20} {:<15}".format("Kode", "Nama Barang", "Status"))
    for barang in data_barang:
        print("{:<8} {:<20} {:<15}".format(
            barang[0], barang[1], barang[2]))


# PERTEMUAN 9: for, while, pola do-while, nested loop
def pertemuan_9():
    while True:
        print("\nPERTEMUAN 9 - PERULANGAN")
        print("1. Tampilkan laporan (for)")
        print("2. Contoh pola do-while")
        print("3. Tampilkan nama per karakter (nested loop)")
        print("0. Kembali")
        pilih = input("Pilih: ")

        if pilih == "1":
            for barang in data_barang:
                print(barang[0], barang[1], barang[2])
        elif pilih == "2":
            # Python tidak memiliki do-while langsung.
            # Proses dilakukan dahulu, kondisi diperiksa setelahnya.
            while True:
                print("Proses dijalankan minimal satu kali.")
                ulang = input("Ulangi? (y/t): ")
                if ulang != "y":
                    break
        elif pilih == "3":
            for barang in data_barang:
                print(barang[1], end=": ")
                for huruf in barang[1]:
                    print(huruf, end=" ")
                print()
        elif pilih == "0":
            break
        else:
            print("Pilihan tidak valid.")


# PERTEMUAN 10: tipe data, casting, operator, bitwise, presisi
def pertemuan_10():
    teks = "10"
    angka = int(teks)       # casting eksplisit
    angka_desimal = angka + 0.5  # int dikonversi ke float

    print("\nPERTEMUAN 10 - TIPE DATA DAN OPERATOR")
    print("Teks:", teks, type(teks))
    print("Angka:", angka, type(angka))
    print("Angka desimal:", angka_desimal, type(angka_desimal))
    print("Batas integer: Python int dapat membesar sesuai memori yang tersedia.")

    print("2 + 3 * 4 =", 2 + 3 * 4)  # precedence
    print("Apakah ada laporan?", len(data_barang) > 0)

    # Bitwise flag: 1 = member, 2 = laporan prioritas
    flag = 1 | 2
    print("Flag:", flag)
    print("Member aktif?", (flag & 1) != 0)

    print("0.1 + 0.2 =", 0.1 + 0.2)
    print("Format 2 desimal: {:.2f}".format(0.1 + 0.2))
    input("Tekan Enter untuk kembali...")


# PERTEMUAN 11: list dinamis dan perubahan data
def pertemuan_11():
    kode = "L" + str(len(data_barang) + 1).zfill(3)
    nama = input("Nama barang yang dilaporkan: ")
    status = input("Status (Hilang/Ditemukan): ")

    if nama != "" and (status == "Hilang" or status == "Ditemukan"):
        data_barang.append([kode, nama, status])
        print("Laporan ditambahkan:", kode)
    else:
        print("Input tidak valid. Periksa nama dan status.")


# PERTEMUAN 12: array 1D, string, input/output terformat
def pertemuan_12():
    nama_barang = []
    for barang in data_barang:
        nama_barang.append(barang[1])

    print("\nPERTEMUAN 12 - ARRAY 1D DAN STRING")
    print("Daftar nama barang:", nama_barang)

    teks = input("Masukkan teks untuk melihat karakter: ")
    karakter = list(teks)
    print("Karakter:", karakter)
    tampilkan_barang()


# PERTEMUAN 13: Linear Search, Bubble Sort, Selection Sort
def pertemuan_13():
    print("\nPERTEMUAN 13 - SEARCHING DAN SORTING")
    print("1. Cari barang")
    print("2. Bubble Sort berdasarkan nama")
    print("3. Selection Sort berdasarkan kode")
    pilih = input("Pilih: ")

    if pilih == "1":
        nama_cari = input("Nama barang: ")
        ditemukan = False
        for barang in data_barang:  # Linear Search
            if barang[1] == nama_cari:
                print("Ditemukan:", barang)
                ditemukan = True
                break
        if not ditemukan:
            print("Barang tidak ditemukan.")

    elif pilih == "2":
        daftar = data_barang.copy()
        for i in range(len(daftar) - 1):
            for j in range(len(daftar) - 1 - i):
                if daftar[j][1] > daftar[j + 1][1]:
                    daftar[j], daftar[j + 1] = daftar[j + 1], daftar[j]
        print("Hasil Bubble Sort:")
        for barang in daftar:
            print(barang)

    elif pilih == "3":
        daftar = data_barang.copy()
        for i in range(len(daftar) - 1):
            indeks_min = i
            for j in range(i + 1, len(daftar)):
                if daftar[j][0] < daftar[indeks_min][0]:
                    indeks_min = j
            daftar[i], daftar[indeks_min] = daftar[indeks_min], daftar[i]
        print("Hasil Selection Sort:")
        for barang in daftar:
            print(barang)
    else:
        print("Pilihan tidak valid.")


# PERTEMUAN 14: fungsi, parameter, variabel lokal, return
def jumlah_huruf(nama):
    hasil = len(nama)  # variabel lokal
    return hasil


def pertemuan_14():
    nama = input("Masukkan nama barang: ")  # parameter aktual
    hasil = jumlah_huruf(nama)             # parameter formal: nama
    print("Jumlah karakter nama barang:", hasil)
    input("Tekan Enter untuk kembali...")


# PERTEMUAN 15: rekursi dan matriks 2D
def hitung_rekursif(indeks):
    if indeks >= len(data_barang):  # base case
        return 0
    return 1 + hitung_rekursif(indeks + 1)


def pertemuan_15():
    print("\nPERTEMUAN 15 - REKURSI DAN MATRIKS")
    print("Jumlah laporan (rekursif):", hitung_rekursif(0))

    # Matriks 2D sederhana: [status, jumlah]
    rekap = [["Hilang", 0], ["Ditemukan", 0]]
    for barang in data_barang:
        for baris in rekap:
            if barang[2] == baris[0]:
                baris[1] += 1

    print("\nRekap status:")
    print("{:<15} {:>8}".format("Status", "Jumlah"))
    for baris in rekap:
        print("{:<15} {:>8}".format(baris[0], baris[1]))


# Menu utama: while menjaga menu tetap berjalan
def menu_utama():
    while True:
        print("\n============= LOST & FOUND =============")
        print("1. Pertemuan 9 - Perulangan")
        print("2. Pertemuan 10 - Tipe data dan operator")
        print("3. Pertemuan 11 - Array dinamis")
        print("4. Pertemuan 12 - Array 1D dan string")
        print("5. Pertemuan 13 - Searching dan sorting")
        print("6. Pertemuan 14 - Fungsi")
        print("7. Pertemuan 15 - Rekursi dan matriks")
        print("0. Keluar")

        pilihan = input("Pilih pertemuan: ")

        if pilihan == "1":
            pertemuan_9()
        elif pilihan == "2":
            pertemuan_10()
        elif pilihan == "3":
            pertemuan_11()
        elif pilihan == "4":
            pertemuan_12()
        elif pilihan == "5":
            pertemuan_13()
        elif pilihan == "6":
            pertemuan_14()
        elif pilihan == "7":
            pertemuan_15()
        elif pilihan == "0":
            print("Terima kasih.")
            break
        else:
            print("Pilihan tidak valid.")


menu_utama()
