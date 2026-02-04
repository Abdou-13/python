# Exercice 8 — Mini chatbot enrichi

# import datetime

while True:
    message = input("Vous : ").lower()

    if message in ["quit", "aurevoir"]:
        print("Chatbot : Au revoir !")
        break
    elif message == "bonjour":
        print("Chatbot : Bonjour ! Comment puis-je vous aider ?")
    elif message == "prix":
        print("Chatbot : Nos tarifs commencent à 10 000 FCFA.")
    elif message == "aide":
        print("Chatbot : Vous pouvez poser vos questions, je suis là pour vous aider.")
    # elif message == "heure":
    #     heure_actuelle = datetime.datetime.now().strftime("%H:%M")
    #     print(f"Chatbot : Il est {heure_actuelle}.")
    elif message == "merci":
        print("Chatbot : Avec plaisir !")
    elif message == "help":
        print("Chatbot : Commandes disponibles → bonjour, prix, aide, merci, aurevoir/quit")
    else:
        print("Chatbot : Je n'ai pas compris…")
