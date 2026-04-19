import re
from datetime import datetime
def ekstrak_hitung_tanggal(text):
    pola_tanggal = r'\b\d{4}-\d{2}-\d{2}\b'
    tanggal = re.findall(pola_tanggal, text)
    
    hasil = []
    sekarang = datetime.now()
    for tgl_str in tanggal:
        try:
            tgl = datetime.strptime(tgl_str, '%Y-%m-%d') 
            tanggal_baru = tgl.strftime("%d-%m-%Y")        
            selisih = (sekarang - tgl).days               
            
            hasil.append(f"{tgl_str} 00:00:00 selisih {selisih} hari")
        except ValueError:
            continue

    return hasil

inputan_text = input("Masukkan kalimat : ")
hasil = ekstrak_hitung_tanggal(inputan_text)

for item in hasil:
    print(item)
