# Exercice 4 — Vérification téléphone

numero = input("Entrez un numéro de téléphone : ")

try:
    # Vérifier longueur
    if len(numero) != 9:
        raise ValueError("Le numéro doit contenir exactement 9 chiffres.")
    
    # Vérifier que ce sont bien des chiffres
    if not numero.isdigit():
        raise ValueError("Le numéro doit contenir uniquement des chiffres.")
    
    # Vérifier le premier chiffre
    if numero[0] not in ["7", "3"]:
        raise ValueError("Le numéro doit commencer par 7 ou 3.")
    
    print("Numéro valide :", numero)

except ValueError as e:
    print("Erreur :", e)
