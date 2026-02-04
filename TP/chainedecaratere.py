# "hello" in "hello world"  # True
# "bye" not in "hello world"  # True
# message = "Hello"
# # message[0] = "J"  #   TypeError# Créer une nouvelle chaîne
# nouveau = "J" + message[1:]  # "Jello"
# print(message)  # "Hello" (inchangé)
# texte = "Python"
# #        012345     (positif)#       -6-5-4-3-2-1  (négatif)
# print(texte[0])    # "P"
# print(texte[-1])   # "n"
# print(len(texte))  # 6
# texte = "Python Programming"
# texte[0:6]     # "Python"
# texte[7:]      # "Programming"
# texte[:6]      # "Python"
# texte[::2]     # "Pto rgamn"
# texte[::-1]    # Inversé
# # Concaténation (+)
# nom = "Albert" + " " + "Einstein"
# # Répétition (*)
# ligne = "-" * 10  # "----------"# Appartenance (in, not in)
# "Python" in "Python est génial"  # True
# "java" not in "Python"           # True
# # Lexicographique
# "apple" < "banana"   # True
# "Apple" < "apple"    # True# Égalité (sensible à la casse)
# "hello" == "hello"   # True
# "Hello" == "hello"   # False
# texte = "  Python PROG  "
# texte.upper()      # "  PYTHON PROG  "
# texte.lower()      # "  python prog  "
# texte.strip()      # "Python PROG"
# texte.title()      # "  Python Prog  "
# texte.capitalize() # "  python prog  "
# texte.swapcase()   # "  pYTHON prog  "
# texte = "Python est Python"
# texte.find("Python")    # 0
# texte.rfind("Python")   # 11
# texte.count("Python")   # 2
# texte.startswith("Py")  # True
# texte.endswith("on")    # True
# texte.index("est")      # 7
# texte = "J'aime Java"
# # Remplacer
# nouveau = texte.replace("Java", "Python")
# # "J'aime Python"# Supprimer
# tel = "06-12-34-56"
# tel.replace("-", "")  # "06123456"
# # split() - Diviser
# phrase = "Python est génial"
# mots = phrase.split()
# # ['Python', 'est', 'génial']# join() - Joindre
# mots = ['Python', 'est', 'génial']
# " ".join(mots)
# # "Python est génial"
# "123".isdigit()      # True
# "Hello".isalpha()    # True
# "Hello123".isalnum() # True
# "   ".isspace()      # True
# "HELLO".isupper()    # True
# "hello".islower()    # True
# # Position
# "Je suis {} et j'ai {} ans".format(
#     "Alice", 25
# )
# # Index
# "{0} + {1} = {2}".format(3, 4, 7)
# # Nom
# "Nom: {n}, Age: {a}".format(
#     n="Bob", a=30
# )
# nom = "Alice"
# age = 25
# # Variables
# f"Je suis {nom}, {age} ans"
# # Expressions
# f"{10} + {20} = {10 + 20}"
# # Formatage
# f"{3.14159:.2f}"    # "3.14"
# f"{1234567:,}"      # "1,234,567"
# nom = "Bob"
# # Alignement
# f"{nom:>10}"   # "       Bob"

# f"{nom:<10}"   # "Bob       "
# f"{nom:^10}"   # "   Bob    "# Pourcentage
# f"{0.856:.1%}"  # "85.6%"
# # Support natif
# message = "Bonjour  "
# # Fonctions
# ord("A")     # 65
# chr(65)      # "A"
# chr(0x1F600) # ""# Échappement
# "\u2764"     # ""
# # Alignement
# "Hi".center(10)    # "    Hi    "
# "Hi".ljust(10)     # "Hi        "
# "Hi".rjust(10)     # "        Hi"
# "42".zfill(5)      # "00042"# partition
# email = "user@example.com"
# u, sep, d = email.partition("@")
# # u="user", sep="@", d="example.com"
# name = "Alice"
# age = 30
# message = f"My name is {name} and next year I'll be {age + 1}."
# # Texte vers Binaire
# text = "Hello"
# binary = text.encode('utf-8')  # str.encode()# Binaire vers Texte
# text_back = binary.decode('utf-8')  # bytes.decode()efgygyfe
nb = int(input("Entrez un nombre entier: "))
p = 1
for i in str(nb):
    p *= int(i)
print("Le produit des chiffre est:", p)
print('*'*22)
for i in str(nb):
    if int(i) % 2 == 1:
        print(f'table de {i}')
        for j in range(1, 13):
            print(f'{i} x {j} = {int(i) * j}')