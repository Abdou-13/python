# Exercice 9 — Validation e-mail

email = input("Entrez votre adresse e-mail : ")

try:
    # Vérifier qu'il y a exactement un '@'
    if email.count("@") != 1:
        raise ValueError("L'adresse e-mail doit contenir exactement un '@'.")
    
    # Vérifier qu'il n'y a pas d'espaces
    if " " in email:
        raise ValueError("L'adresse e-mail ne doit pas contenir d'espaces.")
    
    # Séparer en deux parties
    partie_avant, partie_apres = email.split("@")
    
    if not partie_avant or not partie_apres:
        raise ValueError("Texte requis avant et après '@'.")
    if "." not in partie_apres:
        raise ValueError("Le domaine après '@' doit contenir un point (ex: gmail.com).")
    print("Adresse e-mail valide :", email)

except ValueError as e:
    print("Erreur :", e)
