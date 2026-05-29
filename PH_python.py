print('='*40)
print('bengkel servis pelanggan')
print('='*40)


nama = input("nama pelanggan:")
tahun_lahir = int(input("umur pelanggan :"))
jumlah_item = int(input("jumlah item servis yang dipilih :"))
harga = int(input("harga per item servis :"))

tahun_sekarang = 2025
total = jumlah_item * harga
biaya_tambahan = total + 50000
pajak = total + 10/100
hasil_akhir = total + biaya_tambahan + pajak
diskon = hasil_akhir >500000/ umur >= 20

print("total biaya dasar",total)
print("biaya tambahan", biaya_tambahan)
print("pajak", pajak )
print("hasil akhir", hasil_akhir)
print("diskon : ", diskon)


