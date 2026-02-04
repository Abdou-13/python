 # TP CHAPITRE 1 - Python Fondations
 # Nom : NDIAYE
 # Prénom : ABDOU 
 # Date : 01/11/2025
             # === EXERCICE 1 : CALCULATEUR DE TAXES ===
print("=== CALCULATEUR DE PRIX TTC ===")
# À COMPLÉTER# 1. Demandez le prix HT et convertissez en float
prix_ht = float(input("entre le Prix Hors Taxes"))
# 2. Demandez le taux de TVA et convertissez en float
taux_tva = float(input("entre le Taux de TVA"))
# 3. Calculez le montant de la TVA
montant_tva = prix_ht * (taux_tva / 100)
# 4. Calculez le prix TTC
prix_ttc = prix_ht + montant_tva
# Affichage des résultats (formatage avec 2 décimales)
print("-" * 40)
print(f"Prix HT        : {prix_ht:.2f} €")
print(f"TVA ({taux_tva}%)     : {montant_tva:.2f} €")
print(f"Prix TTC       : {prix_ttc:.2f} €")
print("=" * 40)
             # === EXERCICE 2 : CONVERSION DE TEMPÉRATURE ===
print("\n=== CONVERTISSEUR DE TEMPÉRATURE ===")
 # À COMPLÉTER
 # 1. Demandez la température en Celsius
celsius = float(input("Donner la Température en celsius"))
# 2. Convertissez en Fahrenheit
fahrenheit = (celsius * 9/5) + 32
kelvin = celsius + 273.15
# 3. Convertissez en Kelvin
 # Affichage (arrondi à 2 décimales)
print("-" * 40)
print(f"Température saisie : {celsius}°C")
print(f"En Fahrenheit      : {round(fahrenheit, 2)}°F")
print(f"En Kelvin         : {round(kelvin, 2)} K")
print("=" * 40)
 # BONUS : Affichez le type de la variable celsius
print(f"Type de 'celsius' : {type(celsius)}")
 # === EXERCICE 3 : ANALYSE DE RECTANGLE ===
import math
print("\n=== PROPRIÉTÉS D'UN RECTANGLE ===")
 # À COMPLÉTER
 # 1. Demandez la longueur en mètres
longueur = float(input("entre la longueur en metres"))
# 2. Demandez la largeur en mètres
largeur = float(input("entre la  largeur  en metres"))
# 3. Calculez le périmètre
perimetre = 2 * (longueur + largeur)
# 4. Calculez l'aire
aire = longueur * largeur
# 5. Calculez la diagonale (utilisez ** 0.5 pour la racine carrée)
 # Ou utilisez math.sqrt()
#diagonale =  (largeur**2 + longueur**2) **0.5
diagonale = math.sqrt (largeur**2 + longueur**2)
  # Affichage
print("-" * 40)
print(f"Longueur   : {longueur} m")
print(f"Largeur    : {largeur} m")
print(f"Périmètre : {perimetre} m") 
print(f"Aire      : {aire} m²")
print(f"Diagonale : {round(diagonale, 2)} m")
print("=" * 40)
 # === EXERCICE 4 : GÉNÉRATEUR DE BADGE ===
print("\n=== GÉNÉRATEUR DE BADGE ===")
 # À COMPLÉTER
 # 1. Demandez le prénom
prenom = input("Quel est votre Prenom")
# 2. Demandez le nom
nom = input("Quel est votre nom")
# 3. Demandez le département
departement = input("Votre Departement")
# 4. Formatez le prénom (Capitale : première lettre majuscule)
prenom_formate = prenom.capitalize()
# 5. Formatez le nom (MAJUSCULES)
nom_formate = nom.upper()
# 6. Créez l'identifiant (première lettre prénom + nom en minuscules)
identifiant = prenom[0].lower() + nom.lower()
 # Affichage du badge
print("\n" + "=" * 40)
print("          BADGE D'IDENTIFICATION")
print("=" * 40)
print(f"  Prénom      : {prenom_formate}")
print(f"  Nom         : {nom_formate}")
print(f"  Département : {departement.lower()}")
print(f"  ID          :  {identifiant}")    
print("=" * 40)
# === EXERCICE 5 : CALCULATEUR DE CYLINDRE ===
import math
print("\n=== ANALYSE D'UN CYLINDRE ===")
 # À COMPLÉTER
 # 1. Demandez le rayon de la base (en mètres)
rayon = float(input("Entre le rayon en metres "))
# 2. Demandez la hauteur (en mètres)
hauteur = float(input("Entre la hauteur en metres "))
# 3. Calculez le volume (utilisez math.pi et **)
volume = math.pi * (rayon ** 2) * hauteur
capacite_litres = int(volume * 1000)
# 4. Calculez la capacité en litres ENTIERS (utilisez //)
 # 5. Convertissez la hauteur en centimètres
hauteur_cm = hauteur * 100
# Affichage
print("-" * 50)
print(f"Rayon de la base : {rayon} m")
print(f"Hauteur          : {hauteur} m ({hauteur_cm} cm)")    
print(f"Volume           : {round(volume, 4)} m³")
print(f"Capacité         : {capacite_litres} litres")  
print("=" * 50)
 # === EXERCICE 6 : PERMUTATION ===
print("\n=== PERMUTATION DE VARIABLES ===")
 # Initialisation
A = 100
B = 200
print(f"Avant l'échange : A = {A}, B = {B}")
 # À COMPLÉTER
 # Permutez A et B en UNE SEULE ligne (sans variable temporaire)
A, B = B,A
print(f"Après l'échange : A = {A}, B = {B}")
 # Partie 2 : avec input()
prenom1 = input("\nEntrez le premier prénom : ")
prenom2 = input("Entrez le deuxième prénom : ")
print(f"\nAvant : prenom1 = {prenom1}, prenom2 = {prenom2}")
 # Échange
prenom1, prenom2 = prenom2,prenom1
print(f"Après : prenom1 = {prenom1}, prenom2 = {prenom2}")