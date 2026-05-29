umur = int(input("Masukan umur penggunjung: "))
tinggi = int(input("masukan tinggi badan (cm): "))

if umur >= 10 :
    print("boleh naik wahana.")

    if tinggi >= 130:
        print("kategori : Wahana Ekstrem")
    else:
        print(("kategori : Wahana Anak-anak"))
else:
    print("maaf, belum boleh naik wahana")