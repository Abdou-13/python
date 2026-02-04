# Exercice 5 — IMC Sécurisé

try:
    poids = float(input("Entrez votre poids (kg) : "))
    taille = float(input("Entrez votre taille (m) : "))

    if poids <= 0 or taille <= 0:
        raise ValueError("Le poids et la taille doivent être des valeurs positives.")

    imc = poids / (taille ** 2)

    # Déterminer la catégorie
    if imc < 18.5:
        categorie = "Maigreur"
    elif imc < 25:
        categorie = "Normal"
    elif imc < 30:
        categorie = "Surpoids"
    else:
        categorie = "Obésité"

    print(f"IMC : {imc:.2f} → Catégorie : {categorie}")

except ValueError as e:
    print("Erreur :", e)
