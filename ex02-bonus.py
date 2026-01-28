age = input("Quel est votre age ? ")

# J'essaye de transformer mon age en nombre
try:
    age = int(age)
except:
    # Si jamais il y a une erreur, au lieu de crash mon script
    # J'arrive dans le except, et j'affiche un message d'erreur moi meme avant d'exit le script
    print("Merci d'entrer un nombre valide")
    exit()

if age >= 18:
    print("Majeur")
elif age < 0:
    print("Vous n'etes pas encore né")
else:
    print("Mineur")