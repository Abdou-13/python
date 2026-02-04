 # Exercice 1 — Nettoyage d'une phrase

                # 1. Demander une phrase
phrase = input("Entrez une phrase : ")
                # 2. Initialiser les compteurs
nbr_caracteres = len(phrase)
nbr_lettres = 0
nbr_espaces = 0
nbr_voyelles = 0
voyelles = "aeiouy"
                # 3. Parcourir chaque caractère
for char in phrase:
    if not char.isalpha() and not char.isspace():
        continue  # ignorer la ponctuation
    if char.isalpha():
        nbr_lettres += 1
        if char.lower() in voyelles:
            nbr_voyelles += 1
    elif char.isspace():
        nbr_espaces += 1
                # 4. Afficher les résultats
print("Nombre total de caractères :", nbr_caracteres)
print("Nombre de lettres :", nbr_lettres)
print("Nombre d'espaces :", nbr_espaces)
print("Nombre de voyelles :", nbr_voyelles)
