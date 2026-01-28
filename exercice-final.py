nameList = ["Alice", "Bob", "Charlie", "David", "Emma"]

# Strip permet de supprimer les espaces inutiles avant et apres une chaine de caractere
askedName = input("Quel est votre prénom ? ").strip()

# len() permet de compter le nombre d'element d'une liste
print("Il y a", len(nameList), 'personnes autorisées')

for name in nameList:
    # lower() permet de transformer une chaine de caractere en minuscule
    if name.lower() == askedName.lower():
        print(f"Bonjour {name}, Accès Autorisé")
        exit()

print("Accès refusé")