phrase = ("Entrez un bail  :").lower()
nbr_voyelles = 0
voyelles = "aeiouy"
for i in phrase:
    if i in voyelles:
            nbr_voyelles += 1
            print("Nombre de voyelles :", nbr_voyelles)
print('/*/'*12)
n = int(input('entre un bail en nombre :'))
factoriel = 1
for i in range(1, n + 1):
    factoriel *= i
print(f'Le factoriel de", {n}, "est", {factoriel}')
try:
    x = int(input("Entrez un nombre entier : "))
    if x < 0:
        raise ValueError("Le nombre doit être positif.")
    racine_carree = x ** 0.5
    print("La racine carrée de", x, "est", racine_carree)

except ValueError as e:
    print("Erreur :", e)















