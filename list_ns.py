#sebuah klinik ingin membuat sistem antrean pasien sederhana.pasien baru akan masuk ke akhir antrean.namun,jika ada 
#pasien gawat darurat (VIP),pasien tersebut harus dimasukkan ke posisi antrean paling depan.setelah pasien ditangani,
#nama merekan harus dihapus dari daftar antrean.sistem juga harus bisa menampilkan 3 pasien pertama yang akan dipanggil

antrean_pasien = ["rafi","citra","juan"]
print("Antrean awal:", antrean_pasien)

antrean_pasien.append("lia")
print("setelah lia mendaftar:",antrean_pasien)

antrean_pasien.insert(0,"zaki (VIP)")
print("setelah zaki (VIP) tiba:",antrean_pasien)
 
tiga_teratas = antrean_pasien[:3]
print("tiga pasien yang akan dipanggil selanjutnya:",tiga_teratas)

pasien_selesai = antrean_pasien.pop(0)
print(f"pasien (pasien selesai) telah selesai")
print("antrean saat ini:",antrean_pasien)


