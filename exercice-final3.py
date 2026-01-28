nameList = ["Alice", "Bob", "Charlie", "David", "Emma"]

askedName = input("Quel est votre prénom ? ")

if askedName in nameList:
    print("Accès authorisé")
else:
    print("Accès refusé")