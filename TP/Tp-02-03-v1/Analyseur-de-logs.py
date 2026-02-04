# Exercice 10 — Analyseur de logs

contenu = """Nom: Alice
Age: 22
Ville: Dakar
Nom: Bob
Age: 25
Ville: Thiès
Nom: Charlie
Age: 30
Ville: Saint-Louis
"""

try:
    if contenu == "":
        raise ValueError("Contenu vide")

    lignes = contenu.splitlines()

    nbr_lignes = 0
    nbr_mots = 0
    nbr_caracteres = 0

    for ligne in lignes:
        if not (ligne_nettoyee := ligne.strip()):
            continue
        nbr_lignes += 1
        nbr_mots += len(ligne_nettoyee.split())
        nbr_caracteres += len(ligne_nettoyee)

    print("========== RAPPORT ==========")
    print("Lignes non vides  :", nbr_lignes)
    print("Nombre de mots    :", nbr_mots)
    print("Caractères        :", nbr_caracteres)
    print("=============================")

except ValueError as e:
    print("Erreur :", e)
