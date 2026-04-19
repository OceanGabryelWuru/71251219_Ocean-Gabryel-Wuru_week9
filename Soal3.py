import re
def delete_space(kalimat):
    kata = kalimat.split()
    return ' '.join(kata)

inputan = input("Masukkan kalimat : ")

kalimat_bersih = delete_space(inputan)
print(f"Kalimat setelah spasi dihapus : '{kalimat_bersih}'")