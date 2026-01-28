nameList = ["Alice", "Bob", "Charlie", "David", "Emma"]

askedName = input("Quel est votre prénom ? ")
authorized = False

for name in nameList:
    if name == askedName:
       authorized = True

if authorized:
    print("Accès authorisé")
else:
    print("Accès refusé")