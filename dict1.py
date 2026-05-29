karakter_game = {
"nama"   :"arthur",
"role"   :"fighter",
"level"  :15,
"senjata":"excalibur"}

print("Nama:",karakter_game["nama"])
print("Mana",karakter_game.get("Mana","tidak pakai mana"))

karakter_game.update({"level":16})
karakter_game.setdefault("armor","steel plate")

print("\---STATUS LENGKAP---")
for key,value in karakter_game.items():
    print(f"(key):{value}")