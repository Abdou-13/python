import qrcode

# Configuration du QR Code
qr = qrcode.QRCode(
    version=1,  # Taille du QR Code (1 est le plus petit, jusqu'à 40)
    error_correction=qrcode.constants.ERROR_CORRECT_H,  # Haut niveau de correction d'erreur
    box_size=10, # Nombre de pixels par "boîte" (taille de l'image)
    border=4,    # Épaisseur de la bordure blanche (4 est le standard)
)

# Ajout des données
qr.add_data("https://www.google.com")
qr.make(fit=True)

# Création de l'image avec des couleurs personnalisées
img = qr.make_image(fill_color="black", back_color="white")

# Sauvegarde
img.save("mon_qrcode_personnalise.png")

print("QR Code personnalisé généré !")