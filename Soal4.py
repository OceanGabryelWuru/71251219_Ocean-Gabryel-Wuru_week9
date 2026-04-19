def cari_kata_extreem(kalimat):
    kata = kalimat.split()

    if not kata:
        return None, None
    kata_terpendek = min(kata, key=len)
    kata_terpanjang = max(kata, key=len)
    return kata_terpendek, kata_terpanjang

kalimat_input = input("Masukkan sebuah kalimat : ")
pendek, panjang = cari_kata_extreem(kalimat_input)

if pendek and panjang:
    print(f"terpendek : '{pendek}'")
    print(f"terpanjang : '{panjang}'")
else:
    print("Kalimat tidak ada/kosong!")