# Exercice 3 — Analyse d'un court texte

texte = "Python est un langage puissant et Python est très utilisé."

# Découper le texte en mots
mots = texte.split()

# Nombre de mots
nbr_mots = len(mots)

# Compter occurrences de "Python" (insensible à la casse)
occurrences_python = sum(1 for mot in mots if mot.lower() == "python")

# Vérifier si "langage" est présent
present_langage = "langage" in texte.lower()

# Afficher les résultats
print("Nombre de mots :", nbr_mots)
print("Occurrences de 'Python' :", occurrences_python)
print("Le mot 'langage' est présent :", present_langage)
