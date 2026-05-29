#for i range (1,5)
#1234
#(0,7)
#123456
# looping (while) list advanced
# while loop = peluangan yang terus berjalan selama syratnya terpenuhi
# anologi = lari keliling lapangan sampai capek
# (jumlah tidak pasti,tergantung kondisi)  

# sintaks dasar
# nyawa = 3
# while nyawa >0 :
#    print("masih hidup!,main lagi")
#    nyawa = -1
#print ("game over")

#GENETICS
#while true 
#    jawab = input("mau berhanti!(y/n).")
#    if jawab == 'y'
#        print("oke,bye!")
#    print("lanjut lagi...")


###
import random

angka_rahasia = random.randint(1,10)
tebakan = 0
print("===GAME TEBAK ANGKA===")
print("komputer menyimpan angka 1-10.coba tebak")
while tebakan = angka_rahasia:
    tebakan = int(input("mesukan tebakan:")) 
    if tebakan > angka angka_rahasia : 
        print("kejauhan! coba angka lebih kecil.")
    elif tebakan < angka_rahasia
        print("kekecilan! coba angka lebih kecil") 
    else :
        print("Selamat! tebakanmu benar!") 
while > 0 :
    print("masih hidup,main lagi")
    nyawa = -1
    print (game over)




------------------------------------------------------------------------------------------------------------------
#catatan 
#pengertian list
#list dalam python adalah struktur data dinamis dan mutable(dapat diubah)
#fungsi dan kegunaan list:
#pengumpulan data:
#(mengelompokan data yang saling berkaitan tanpa harus membuat banyak variabel terpisah)
#manipulasi data dinamis
#pernyortiran & analisis

#studi kasus terkini loT & list
#list digunakan dalam pemrosesan data sensor loT (internet of things),misalnya ,menyimpan riwayat suhu yang direkam
#setiap jam selama satu hari penuh ke dalam sebuah angka_rahasia
#selanjutnya,data terdebut dianalisis untuk mencari suhu rata rata,suhu ekstrim,atau membuang data anomali(noise)

#MENAMBAHKAN ELEMEN KELIST
#.APPEND             :menambahkan item di akhir list
#.INSENT(index,item) : menyisipkan item pada indeks tertentu yang ditentukan 
#.EXTEND(interable)  : menggabungkan list lain ke dalam list saat ini

#MENGHAPUS ELEMEN DARI LIST
#.REMOVE(item) :menghapus item berdasarkan nilainya hanya yang pertama ditemukan 
#.POP(index)   :menghapus dan mengembalikan nilai berdasarkan indeks.jika kosong menghapus indeks terakhir
#.clear()      :mengosongkan seluruh isi list sekaligus 


#SLICING: memotong list
#mengambil sebagian elemen dengan sintaks [start:stop:step]:
#tiga_data_pertama = data_suhu[0:3]
#catatan:indeks stop bersifat eksklusif-elemen pada indeks tersebut tidak ikut  diambil.jadi[0:3]mengambil indeks
#1,2 dan 3

#SORTING
#mengurutkan (sorting)
#.sort()-mengurutkan secara permanen (Ascending)
#.sort(reverse-true)-mengurutkan nenurun (descending).

#RINGKASAN: MODE LIST PYTHON
#METODE :.append();.insert();.extend;.remove();.pop();.sort();[start:stop]
#FUNGSI :tambahkan di akhir;sisipkan diindeks;gabung list lain;hapus berdasarkan nilai;hapus & kembalikan;urutkan
#permanen;SLICING
#CONTOH :list.append("Deni");list.insert(0,"VIP");list.extend(1,2,3);list.remove("andi");list.pop(0);list.sort
#(reverse=True);list[:3]

#DICTIONARY
#Defisi
#dictionary adalah sturture data multable (bisa diubah) yang menyimpan data dalam format pasangan Key-Value (kunci
#dan nilai).

#Dictionary tidak mengizinkan duplikasi kunci.
#PERBEDAAN DENGAN LIST
# LIST       : mengggunakan indeks angka berurutan (0,1,2) untuk mengakses data.
# DICTIONARY : menggunakan label atau nama (key) yang ditemukan sendiri oleh programmer.

#RINGKASAN METODE & OEPERASI DICTIONARY
#METODE            FUNGSI/PENJELASAN                                              contoh sintaks
dict["key"]      :Akses nilai langsung                                                    :hero["nama"]
.get("key",def)  :Akses nilai aman                                                        :hero.get("mana",0)
.keys()          :mengambil daftar semua kunci (key) yang ada                             :hero.keys()
.values()        :mengambil daftar semua nilai (value)yang ada                            :hero.values()
.items()         :mengambil semua pasangan key-value sekaligus                            :hero.items()
.update(dict2)   :menambah data baru atau mengubah data yang sudah ada                    :hero.update("hp":500)
.pop("key")      :menghapus key spesifik dan mengeluarkan nilainya                        :hero.pop("item")
.popitem()       :menghapus & mengeluarkan pasangan dat yang terakhir dimasukan           :hero.popitem()
.clear()         :menghapus seluruh elemen di dalam dictionary.menjadi()                  :hero.clear()
.copy()          :membuat salinan data dictionary ke valiabel lain                        :hero2 = hero.copy()
.setdefault(k,d) :jika key ada,tampikan nilainya.jika tidak,buat key dengan nilai default :hero.setdeafult("rank","bronze")

LIST OF DICTIONARY
gabungan dua struktur data pokok:sebuah list yang setiap elemennya berisi sebuah dictionary-representasi standar 
untuk mengelola data tabel di dalam memori program 

definisi
list of dictionary adalah sebuah list (daftar berurutan)yang setiap elemen di dalamnya berisi sebuah dictionary.
ini adalah representasi standar untuk mengelola data berbentuk tabel berskala kecil di dalam memori program


operasi yang didukung
literasi  :looping seluruh data
pencarian :filter data kondisi
agregasi  :hitung total nilai
sorting   :urutkan data 

LIST OF DICTIONARY dalam kehidupan sehari hari
-(KERANJANG BELANJA E-COMMERCE)
 aplikasi toko online menyimpan seluruh barang belanjaan pengguna di dalam list of dictionaries sebelum pembayaran.
 struktur ini mencegah tertukarnya harga antar barang.saat tombol check out ditekan,program membaca baris per baris
 untuk menjumlahkan total harga
-[TABEL PERINGKAT (LEADERBOARD) TURNAMEN]
 antarmuka klasemen yang muncul di layar adalah visualisasi dari list of dictionaries.daftar tim diurutkan dariposisi
 teratas ke bawah menggunakan metode pengurutan bawaan dengan penjadikan "poin_kemenangan"sebagai kunci utama penentu
 peringkat.
-(RIWAYAT PERTANDINGAN)
 satu pertandingan menghasilkan satu dictionary.ketika pemain menyelesaikan 10 pertandingan,game menyimpan 
 keseluruhan data dalam format list of dictionaries.pertandingan pertama di indeks 0,kedua di indeks 1,dan seterusnya
-(DAFTAR ABSENSI HARIAN) 
 setiap siswa memiliki atribut: Nama,NISN,dan Keterangan (hadir/sakit).sistem sekolah menyimpang data ini sebagai 
 sebuah list panjang.saat menghitung jumlah siswa hadir,program,melakukan looping dari baris paling atas hingga 
 paling bawah.