import random

komputer = random.randint(1,100)
tebakan = 0

while tebakan != komputer :
    tebakan = int(input("masukan angka:"))
    if(tebakan > komputer):
        print("sistem error: kapasitas terlalu besar")
    elif(tebakan < komputer):
        print("sistem error: kapasitas terlalu kecil")
    else :
        print("akses diterima: server kembali online")









