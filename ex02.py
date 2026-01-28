#Exercice 02

age = input("Quel est votre age ? ")

# Permet de verifier que la variable age contient bien un nombre
# Si age est un nombre, alors age.isdigit() renvois True, sinon il renvois False
if age.isdigit():
    # Si oui, on tranforme age (qui de base est une chaine de caractere) en INT (Nombre entier)
    age = int(age)
else:
    # Sinon, on affiche un message et on exit() donc on stoppe le script
    print("Merci d'entrer un nombre valide")
    exit()

if age >= 18:
    print("Majeur")
elif age < 0:
    print("Vous n'etes pas encore né")
else:
    print("Mineur")