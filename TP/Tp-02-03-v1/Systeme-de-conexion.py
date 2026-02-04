# Exercice 6 — Système de connexion

identifiant_correct = "admin"
mot_de_passe_correct = "Python123"

tentatives = 3

while tentatives > 0:
    identifiant = input("Entrez votre identifiant : ")
    mot_de_passe = input("Entrez votre mot de passe : ")

    if identifiant == identifiant_correct and mot_de_passe == mot_de_passe_correct:
        print("Bienvenue,", identifiant)
        break
    else:
        tentatives -= 1
        print("Identifiants incorrects. Tentatives restantes :", tentatives)

else:
    # Ce bloc s'exécute si la boucle se termine sans break
    print("Compte bloqué.")
