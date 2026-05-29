spek_hero = {
"profil":"lancelot",
"tipe_damage":"Physical",
"base_hp":2540,
"base_attack":"124"}
 
# 1.tampilkan attack
print("attack awal:",spek_hero["base_attack"])

# 2.hapus tipe damage
spek_hero.pop("tipe_damage")

# 3. ekstrak elemen terakhir
elemen_terakhir = spek_hero.popitem()

# 4. salin data
spek_cadangan = spek_hero.copy()

# 5. kosongkan data
spek_hero.clear()

# 6. tampilkan hasil
print("\nstatus data:")
print("spek utama:", spek_hero)
print("spek cadangan:", spek_cadangan)

