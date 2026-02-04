# try:
    montant_ht = float(input("Entrez le montant HT : "))
    quantite = int(input("Entrez la quantité : "))

    if quantite <= 0:
        print("Erreur : la quantité doit être positive")
    else:
        total_ht = montant_ht * quantite

        if total_ht > 100000:
            total_ht = total_ht * 0.9

        ttc = total_ht * 1.18
        print("Montant TTC :", ttc)

except ValueError:
    print("Erreur : veuillez entrer des valeurs numériques valides")# l = ['azerty', 'qsdfgh', 'wxcvbn','password','qwzx','letmein','monkey','dragon']
# # ls = l.sort()
# # print(ls)
# '''on demande a l'utilisateur d'entrer un nombre d'elements a saisir .
# les nombres premiers des elements '''
# liste = []
# premiers = []
# while True:
#     True
#     try:
#         n = int(input("entrer le nombre d'elements a saisir: "))
#         break
#     except ValueError:
#         print("Veuillez entrer un nombre entier valide.")

# for i in range (n):
#     while True:
#         try:
#             element = int(input("entrer un element: "))
#             liste.append(element)
#             break
#         except ValueError:
#             print("Veuillez entrer un nombre entier valide.")
        
# print("les elements saisis sont: ", liste)
# print("\n")
# for nombre in liste:
#     cpt = 0
#     for i in range(1, nombre + 1):
#         if nombre % i == 0:
#             cpt += 1
#     if cpt == 2:
#         premiers.append(i)
# print("les nombres premiers sont: ", premiers)


# 1. Saisie des données
# Note : input() renvoie toujours une chaîne (str), on doit donc convertir
entier_saisi = int(input("Saisissez un nombre entier : "))
decimal_saisi = float(input("Saisissez un nombre décimal (ex: 10.5) : "))
chaine_saisie = input("Saisissez une phrase ou un mot : ")

print("-" * 30)

# 2. Affichage des types
print(f"La valeur '{entier_saisi}' est de type : {type(entier_saisi)}")
print(f"La valeur '{decimal_saisi}' est de type : {type(decimal_saisi)}")
print(f"La valeur '{chaine_saisie}' est de type : {type(chaine_saisie)}")

print("-" * 30)

# 3. Addition et résultat
somme = entier_saisi + decimal_saisi
print(f"Résultat de l'addition : {somme}")
print(f"Le type du résultat est : {type(somme)}")

# 1. Calcul sans parenthèses supplémentaires (Priorité naturelle)
resultat_naturel = 2 + 3 * 4 - 5 / 2

# 2. Calcul avec parenthèses pour forcer un ordre différent
# Ici, on force l'addition et la soustraction avant la multiplication/division
resultat_force = (2 + 3) * (4 - 5) / 2

print(f"Résultat sans parenthèses : {resultat_naturel}")
print(f"Résultat avec parenthèses : {resultat_force}")

# --- Bonus : Puissance et Division entière ---
puissance_et_entiere = 2**3 // 2  # 2 au cube (8), puis division entière par 2 (4)
print(f"Résultat Bonus (2**3 // 2) : {puissance_et_entiere}")

'''td3'''
message = "Python" [cite: 43]
try:
    message[0] = "p" [cite: 44]
except TypeError as e:
    print(f"Erreur : {e}") [cite: 45]

# Création d'une nouvelle chaîne [cite: 46]
nouveau_message = "p" + message[1:]
print(f"Original : {message} | Nouveau : {nouveau_message}") [cite: 47]
# Réflexion : L'immuabilité garantit la sécurité des données et optimise la gestion mémoire[cite: 48].
'''td4'''
valeurs = [0, 1, -5, 3.14, "Hello", "", [], [1], None]
print(f"{'Valeur':<10} | {'Résultat bool()':<15} | {'État'}")
for v in valeurs:
    res = bool(v)
    etat = "Truthy" if res else "Falsy"
    print(f"{str(v):<10} | {str(res):<15} | {etat}") [cite: 65]

'''td5'''
# L'évaluation s'arrête dès que le résultat final est certain
print(False and (1/0)) # Affiche False (ne regarde pas 1/0 car le premier terme est False) [cite: 72]
print(True or (1/0))  # Affiche True (ne regarde pas 1/0 car le premier terme est True) [cite: 72]
try:
    print(True and (10/5)) # Exécute normalement -> 2.0 [cite: 72]
except ZeroDivisionError:
    print("Erreur évitée")

'''td6'''
n = int(input("Nombre : "))
# Signe
if n > 0: print("Positif")
elif n < 0: print("Négatif")
else: print("Zéro")

# Parité
print("Pair" if n % 2 == 0 else "Impair")

# Chiffre unique
print("C'est un chiffre" if 0 <= n <= 9 else "C'est un nombre complexe")

'''td7'''
age = int(input("Âge : "))
etudiant = input("Étudiant (oui/non) : ").lower() == "oui"
jour = input("Jour : ").lower()

prix = 20 # Tarif base
if age < 12: prix = 10
elif etudiant or age < 18: prix = 15

if jour in ["samedi", "dimanche"]: prix += 5

print(f"Prix final : {prix}€")
'''td8'''
age = 25
# Version 1
v1 = age >= 18 and age <= 65
# Version 2 (Plus lisible en Python)
v2 = 18 <= age <= 65
print(f"Résultats identiques : {v1 == v2}")
'''td9'''
note = float(input("Note : "))
# Version if/elif/else
if note >= 18: mention = "Excellent"
elif note >= 15: mention = "Bien"
elif note >= 10: mention = "Passable"
else: mention = "Insuffisant"

# Version ternaire imbriquée
mention_t = "Excellent" if note >= 18 else "Bien" if note >= 15 else "Passable" if note >= 10 else "Insuffisant"
print(f"Mention : {mention_t}")
'''td10'''
n = int(input("Table de : "))
for i in range(1, 11):
    print(f"{n} x {i:>2} = {n*i:>3}") [cite: 116]
'''td11'''
nb_notes = int(input("Nombre de notes : "))
notes = []
for i in range(nb_notes):
    notes.append(float(input(f"Note {i+1} : ")))

total = 0
minimum = notes[0]
maximum = notes[0]

for n in notes:
    total += n
    if n < minimum: minimum = n
    if n > maximum: maximum = n

print(f"Moyenne : {total/nb_notes} | Min : {minimum} | Max : {maximum}")
'''td12'''
try:
    a = int(input("Nombre 1 : "))
    b = int(input("Nombre 2 : "))
    print(f"Résultat : {a / b}")
except ValueError:
    print("Erreur : Veuillez entrer des chiffres.")
except ZeroDivisionError:
    print("Erreur : Division par zéro impossible.")
'''td13'''
while True:
    try:
        age = int(input("Âge: "))
        if age < 0 or age > 150:
            raise ValueError("Âge invalide (0-150)")
        break 
    except ValueError as e:
        print(f"Erreur: {e}")
print("Merci !")
'''td14'''
def calculatrice():
    try:
        n1 = float(input("Nombre 1 : "))
        op = input("Opération (+, -, *, /, //, %, **) : ")
        n2 = float(input("Nombre 2 : "))
        
        if op == '+': res = n1 + n2
        elif op == '-': res = n1 - n2
        elif op == '*': res = n1 * n2
        elif op == '/': res = n1 / n2
        elif op == '//': res = n1 // n2
        elif op == '%': res = n1 % n2
        elif op == '**': res = n1 ** n2
        else: return "Opérateur invalide"
        
        print(f"Résultat : {res:.2f}")
    except ZeroDivisionError: print("Division par zéro !")
    except ValueError: print("Entrée numérique invalide")

calculatrice()
# NIVEAU 1 : TYPES DE BASE (Facile)
# TD 1.1 : Reconnaissance des types (int, float, str) et conversion implicite.
# TD 1.2 : Opérations arithmétiques et règles de priorité PEMDAS.
# TD 1.3 : Étude de l'immuabilité des chaînes de caractères.
# TD 1.4 : Valeurs de vérité (Truthy/Falsy) et fonction bool().
# TD 1.5 : Opérateurs logiques (and, or, not) et évaluation court-circuitée.
# NIVEAU 2 : STRUCTURES CONDITIONNELLES
# TD 2.1 : Validation simple avec if/elif/else (positif, pair, chiffre).
# TD 2.2 : Conditions imbriquées pour le calcul d'un tarif de concert.
# TD 2.3 : Comparaisons chaînées (ex: 18 <= age <= 65).
# TD 2.4 : Utilisation de l'opérateur ternaire pour classer des notes.
# TD 2.5 : Validation combinée de données d'inscription (email, mot de passe).
# NIVEAU 3 : BOUCLES (Moyen)
# TD 3.1 : Tables de multiplication avec la boucle for et range().
# TD 3.2 : Analyse et comptage de caractères dans une chaîne.
# TD 3.3 : Validation de saisie utilisateur via une boucle while.
# TD 3.4 : Calcul manuel de statistiques (moyenne, min, max) par accumulation.
# TD 3.5 : Création d'un jeu interactif "Le nombre secret".
# NIVEAU 4 : CHAÎNES DE CARACTÈRES
# TD 4.1 : Indexation, slicing et inversion de mots.
# TD 4.2 : Recherche et remplacement avec .find() et .replace().
# TD 4.3 : Formatage de texte pour générer un reçu de facture aligné.
# TD 4.4 : Validation de la force d'un mot de passe.
# TD 4.5 : Parsing (extraction) des composants d'une adresse email.
# NIVEAU 5 : GESTION DES EXCEPTIONS (Avancé)
# TD 5.1 : Capture des erreurs ValueError et ZeroDivisionError.
# TD 5.2 : Utilisation de la structure complète try/except/else/finally.
# TD 5.3 : Levée d'exceptions personnalisées avec raise.
# TD 5.4 : Création d'une boucle de validation robuste.
# TD 5.5 : Comparaison entre exceptions génériques et spécifiques.
# NIVEAU 6 : INTÉGRATION COMPLÈTE
# TD 6.1 : Création d'une calculatrice robuste (synthèse des concepts).
# TD 6.2 : Programme de gestion d'inventaire avec menu interactif.