# Exercice 2 — Vérification d'un identifiant

identifiant = input("Entrez un identifiant : ")

try:
    # Vérifier longueur
    if len(identifiant) < 5:
        raise ValueError("Identifiant trop court (minimum 5 caractères).")
    
    # Vérifier alphanumérique
    if not identifiant.isalnum():
        raise ValueError("Identifiant doit être alphanumérique (lettres et chiffres uniquement).")
    
    # Vérifier premier caractère
    if identifiant[0].isdigit():
        raise ValueError("Identifiant ne doit pas commencer par un chiffre.")
    
    print("Identifiant valide :", identifiant)

except ValueError as e:
    print("Erreur :", e)
