"""
Autore: Madara Tīruma
Datums: 02.12.26
Mērķis: Aprēķināt varoņā iegūtos punktus
"""
vards = input("Ievadi varoņa vārdu: ")
speks = int(input("Uzbrukuma spēks: "))
veiksme = float(input("Veiksmes koeficients: "))

rezultats = (speks ** 2) * veiksme + speks // 2
print(f"{vards} duelī iegūst {rezultats:.1f} punktus!")

