nilai_ujian = [75,55,90,85,45,95,80]
print("nilai siswa:",nilai_ujian)

nilai_ujian.sort(reverse=True)
print("data dari tertinggi ke terendah:",nilai_ujian)

tiga_teratas = nilai_ujian[:3]
print("3 siswa penerima beasiswa :",tiga_teratas)

tidak_lulus = nilai_ujian.pop(6)
tidak_lulus =  nilai_ujian.pop(5)
print("nilai siswa yang lulus",nilai_ujian)


