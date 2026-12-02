"""
Autors: Diāna Eberliņa
Datums: 2026. gada 2 decembris
Mērķis: Skaitļu dueļa spēle
"""
vards = input("Ievadi varoņa vārdu: ")
speks = int(input("Uzbrukuma spēks: "))
veiksme = float(input("Veiksmes koeficients: "))
rezultats = (speks ** 2) * veiksme + 10
print(f"{vards} duelī iegūst {rezultats:.1f} punktus!")