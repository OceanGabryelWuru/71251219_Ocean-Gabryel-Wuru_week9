def hitung_frekuensi_kata(kalimat, kata):
    tanda_baca = r'''!()-[]{};:'"\,<>./?@#$%^&*_~'''
    kalimat_bersih = ""
    for char in kalimat:
        if char not in tanda_baca:
            kalimat_bersih += char.lower()

    kata2 = kalimat_bersih.split()
    frekuensi = kata2.count(kata.lower())

    return frekuensi

kalimat_input = input("Masukkan kalimat : ")
kata_dicari = input("Masukkan kata yang dicari : ")

jumlah_frekuensi = hitung_frekuensi_kata(kalimat_input, kata_dicari)
print(f"'{kata_dicari}' ada {jumlah_frekuensi} buah")