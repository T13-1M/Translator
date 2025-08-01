import os
from deep_translator import GoogleTranslator

os.system("cls")

def translate():
    dari = input("Dari bahasa (kode bahasa): ")
    tujuan = input("Kebahasa (kode bahasa): ")
    teks = input("Masukkan teks dalam bahasa indonesia: ")
    try:
        sansekerta = GoogleTranslator(source=dari, target=tujuan).translate(teks)
        print(sansekerta)
    except Exception as e:
        print(f"Error: {e}")

while True:
    plh = int(input('''
--- Translate ---
1. Translate
2. Keluar

Masukkan pilihan: '''))

    if plh == 1:
        translate()
    elif plh == 2:
        print("Keluar . . .")
        break
    else:
        print("Pilihan tidak valid.")

    input("Tekan enter untuk kembali . . .")
    os.system("cls")