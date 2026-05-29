def hitung_tarif_parkir():
    print("--- Kalkulator Tarif Parkir ---")
    print("1. Motor\n2. Mobil\n3. Truk")
    
    jenis = int(input("Pilih jenis kendaraan (1/2/3): "))
    durasi = int(input("Masukkan durasi parkir (jam): "))
    
    # Inisialisasi tarif berdasarkan jenis kendaraan
    if jenis == 1: # Motor
        tarif_awal, tarif_lanjut, tarif_max = 2000, 1000, 20000
    elif jenis == 2: # Mobil
        tarif_awal, tarif_lanjut, tarif_max = 5000, 3000, 50000
    elif jenis == 3: # Truk
        tarif_awal, tarif_lanjut, tarif_max = 10000, 7000, 100000
    else:
        print("Pilihan tidak valid")
        return

    # Logika perhitungan
    if durasi > 12:
        total = tarif_max
    elif durasi <= 1:
        total = tarif_awal
    else:
        total = tarif_awal + (durasi - 1) * tarif_lanjut
        
    print(f"Total Biaya Parkir: Rp {total}")

# Memanggil fungsi
hitung_tarif_parkir()