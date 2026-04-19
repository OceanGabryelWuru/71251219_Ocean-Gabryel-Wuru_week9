import re
import random
import string

def email_to_pw(email):
    pola_email = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    email_valid = re.findall(pola_email, email, re.IGNORECASE)

    hasil = []

    for email in email_valid:
        username = email.split('@')[0]

        pw = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
        hasil.append(f"{email} username : {username}, password : {pw}")

    return hasil

inputan_email = input("Masukkan email : ")

hasil = email_to_pw(inputan_email)

for item in hasil :
    print(item)