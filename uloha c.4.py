vek = 18
zostatok = 20
cena_piva = 3

if vek >= 18 and zostatok >= cena_piva:
    zostatok -= cena_piva
    print("môžeš si kupit pivo, zostatok je:", zostatok)
elif vek < 18:
    print("nemozes si kupit pivo")
else:
    print("nemozes si kupit pivo: nemas dost penazi")
print("koniec")

vek = int(input("Zadaj svoj vek:"))
zostatok = float(input("Zadaj zostatok:" ))
cena_piva = 3
if vek >= 18 and zostatok >= cena_piva:
    zostatok -= cena_piva
    print("môžeš si kupit pivo, zostatok je:", zostatok)
elif vek < 18:
    print("nemozes si kupit pivo")
else:
    print("nemozes si kupit pivo: nemas dost penazi")
    
print("koniec")


## Jednodušší úkol:
# Pokud si pivo může koupit, vypište například:
# "Můžeš si koupit pivo! Zůstatek peněz na účtu: 320Kč"
# Pokud si ho koupit nemůže, vypište odpovídající zprávu, například:
# "Nemůžeš si koupit pivo: nesplňuješ podmínky."

# Úkol odevzdejte jako soubor .py



