# Permet d'afficher du texte
print("Hello World !")


print("Bonjour Robin")

# Variables (espaces de stockage d'information)
nom = "Server01" # Chaine de caractere
age = 18 # Integer
actif = True # Boolean

# Permet de demander à l'utilisateur quelque chose et de stocker le résultat dans la variable firstName
firstName = input("Entrez votre prénom : ")

print("Bonjour", firstName, "Vous etes sur le", nom)

# Si condition:
    # Action si vrai
# Sinon:
    # Actions si faux

# def permet de créer une fonction
# Cela permet d'avoir du code réutilisable sans le réecrire
# La parametre "age" est une variable dont la portée se limite uniquement a l'interieur de la fonction
# Elle n'est donc pas dispo en dehors
def isMajor(age):
    if age >= 18:
        print("Vous êtes majeur, entrez.")
    else:
        print("Vous êtes mineur, sortez")

for i in range(5):
    print(i)

# Une liste est un regroupement d'information
# Elle peux contenir du texte, des nombres, des booleans, des objets, d'autres listes etc
liste = ["Abdoulah", "Adel", "Akram", "Ali", "Benjamin"]

# Pour chaque prénom de la liste
# la variable prenom peux etre nommée comme on veux, c'est nous qui choisissons son nom
for prenom in liste:
    # J'affiche le prenom
    print(prenom)

isMajor(10)
isMajor(20)
isMajor(18)