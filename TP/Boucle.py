name = 'Ndiaye'
for c in name:
    print(c)
print('*'*22)
t=[2,5,4,6,-5]
for i in t:
    print(i)
print('*'*22)
n=10
for i in range(n):
    print(i)
print('*'*22)
for i in range(1,n+1,2):
    print(i)
print('*'*22)
for i in range(0,n+1,2):
    print(i)
    
# Avec traitement
texte = "Bonjour"
compteur = 0
for char in texte:
    if char.lower() in "aeiouy":
        compteur += 1
print(f"Voyelles : {compteur}")
print('*'*22)
name = "Ndiaye"
N = 7 
for _ in range(N):
    print(name)
print('*'*22)
for i in range(N):
    print(f'{i}-->{name}')
print('*'*22)
cpt = 0
while cpt< n:
    print(cpt)
    cpt += 1    
nombre = 7
print('*'*22)
n = 7 
cpt = 0
for i in range(2,n):
    if n % i == 0:
        cpt += 1
    if cpt == 0:
        print(f"{n}est premier")    
    else:
        print(f"{n}n'est pas premier ")    

print('*'*22)
for i in range(2, 11):
    resultat = nombre * i
print(f"=== Table de {nombre} ===")
print(f"{nombre} * {i:2d} = {resultat:3d}")
print('*'*22)
mot_de_passe = "SecurePass123"
a_majuscule = False
a_minuscule = False
a_chiffre = False
for char in mot_de_passe:
    if char.isupper():
        a_majuscule = True
    elif char.islower():
        a_minuscule = True
    elif char.isdigit():
        a_chiffre = True
force = 0
if len(mot_de_passe) >= 8:
    force += 1
if a_majuscule:
    force += 1
if a_minuscule:
    force += 1
if a_chiffre:
    force += 1
if force <= 2:
    print("  Mot de passe faible")
elif force == 3:
    print("  Mot de passe moyen")
else:
    print("  Mot de passe fort")
print('*'*22)

hauteur = 5
for i in range(1, hauteur + 1):
    # Espaces pour centrer
    espaces = " " * (hauteur - i)
    # Étoiles pour la ligne
    etoiles = "*" * (2 * i - 1)
    print(espaces + etoiles)

print('*'*22)
import random
nombre_secret = random.randint(1, 100)
tentatives = 0
max_tentatives = 7
print("=== Jeu du Plus ou Moins ===")
print("Devinez le nombre entre 1 et 100")
trouve = False
while tentatives < max_tentatives and not trouve:
    essai = int(input(f"Tentative {tentatives + 1}/{max_tentatives} : "))
    tentatives += 1
    
    if essai == nombre_secret:
        print(f"  Bravo ! Trouvé en {tentatives} tentative(s)")
        trouve = True
    elif essai < nombre_secret:
        print("  Plus grand !")
    else:
        print("  Plus petit !")
if not trouve:
    print(f"  Perdu ! C'était {nombre_secret}")

