#          #Exercice 1 : Manipulation des Entiers

# atm=int(input("entre un entier"))
# double=atm*2
# carre=atm*atm
# triple=atm*3
# print(f"voici son double: {double}")
# print(f"voici son triple: {triple}")
# print(f"voici son carre : {carre}")
#         #Exercice 2 : Calcul avec les Décimaux 
 
# rayon=float(input("entre le rayon "))
# pi=3.14159  
# perimetre=2 * pi * rayon
# Aire=pi * rayon**2
# print(f"voici le perimetre:{perimetre:.5f}")
# print(f"voici l'aire du cercle :{Aire}")
#         #Exercice 3 : Concatenation de Chaînes
 
# prenom=input("entre votre prenom")
# nom=input("entre votre nom ")
# print(f'Bienvenue , {prenom}   { nom}')
#         #Exercice 4 : Manipuler des Booléens 
# Age=int(input("entre votre age "))
# sts= age >= 18
# print(sts)
# # if Age>= 18:
# #     print('True ')
# # else:
# #     print("False")
#         #Exercice 5 : Opérations de Base
# print('entre deux nombre')
# A=int(input('entre un nombre:'))
# B=int(input('entre un nombre:'))
# print(f'Somme  ={A +B }')
# print(f'Difference ={A - B}')
# print(f'Produit ={A * B}')
# print(f'Quotient ={A / B}')
#         #Exercice 6 : Calculer l’IMC (Indice deMasse Corporelle)
# taille=float(input("entrer votre taille en m"))
# poids=float(input("entrer votre poids en kg"))
# IMC=poids / (taille * taille)
# imc_normal=18.5<=IMC<=24.9
# print('Votre IMC est :',IMC)
# print(' IMC est compris entre 18.5 et 24.9 ',imc_normal)
#         #Exercice 7 : Conversion de Types 
# conv=int(input("entrer un entier "))
# con_chaine=str(conv)
# con_float=float(conv)
# print(f"{con_chaine}str :{con_float}float")
#      #Exercice 8 : Compter les Caractèresd’une Chaîne
# uti_phrase=input('entre un phrase')
# long=len(uti_phrase)
# print('this is the lenght of your sentence ',long)
#     #Exercice 9 : Palindrome
#                                 # Demander une saisie à l'utilisateur
# texte = input("Entrez un mot ou une phrase : ")
#                                 # Normaliser le texte : tout en minuscules et sans espaces
# nettoye = texte.replace(" ", "").lower()
#                                 # Vérifier si c'est un palindrome
# est_palindrome = nettoye == nettoye[::-1]
#                                 # Afficher le résultat
# print("Est-ce un palindrome ?", est_palindrome)
#  #Exercice 10 : Conversion Température 
# celcius=int(input("ENTRER LA TEMPERATURE EN CELCIUS:"))
# F = celcius * 9/5 + 32
# print(f"voici la temperature convertie en Fahrenheit:{F}°F")
# 
operation=input("operateur(+,-,*,**,//)?:")
a = int(input("enter un nombre"))
b = int(input("enter un nombre"))
match operation:
    case "+":
        resultat = a + b
    case "-":
        resultat = a - b
    case "//":
        resultat = a // b
    case "*":
        resultat = a * b
    case "/":
        if b != 0:
            resultat = a / b
        else:
            resultat = "Erreur division par zéro"
    case "**":
        resultat = a ** b
    case _:
        resultat = "Opération inconnue"
print(f"{a} {operation} {b} = {resultat}")