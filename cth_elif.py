suhu = float(input("Masukan suhu udara (c): "))

if suhu >= 35 :
    print("Cuaca sangat panas,minum air yang banyak!")
elif suhu >= 25:
    print("Cuaca hangat, cocok untuk beraktifitas diluar.")
elif suhu >= 15:
    print("Cuaca sejuk, bawa jaket ringan")
else :
    print("Cuaca dingin, kenakan jaket tebal.")