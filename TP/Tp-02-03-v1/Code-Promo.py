# Exercice 7 — Code promo (match/case)

code = input("Entrez votre code promo : ")

match code:
    case "WELCOME10":
        reduction = "10 %"
    case "STUDENT20":
        reduction = "20 %"
    case "VIP30":
        reduction = "30 %"
    case _:
        reduction = "Code invalide"

print("Résultat :", reduction)
