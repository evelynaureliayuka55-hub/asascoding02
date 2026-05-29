# program menentukan harga tiket bioskop

umur = int(input("Masukan umur Raka : "))

if umur < 12:
    print("Kategori Tiket: Anak")
    print("Harga: Rp25.000")
else:
    print("Kategori Tiket: Dewasa")
    print("Harga: Rp40.000")