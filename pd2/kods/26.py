"""
Autore: Madara Tīruma
Datums: 02.12.26
Mērķis: Aprēķināt varoņā iegūtos punktus
"""

print( "!!! Lielais skaitļu duēlītis !!!")

vards = input("Ievadi varoņa vārdu: ")
speks = int(input("Uzbrukuma spēks: "))
veiksme = float(input("Veiksmes koeficients: "))

# spēku kāpina kvadrātā, lai tam būtu lielāka ietekme.
# Veiksme maina rezultātu, bet veselā dalīšana dod bonusa punktus.
rezultats = (speks ** 2) * veiksme + speks // 2

print(f"{vards} duelī iegūst {rezultats:.1f} punktus!")

