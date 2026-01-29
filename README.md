# Jeu « C’est plus ! C’est moins ! »

On souhaite créer un petit jeu en Python.

## Principe du jeu
- Le programme choisit un **nombre secret aléatoire**
- L’utilisateur doit deviner ce nombre
- Tant que le nombre n’est pas trouvé :
  - si le nombre proposé est **trop petit**, afficher :  
    `C'est plus !`
  - s’il est **trop grand**, afficher :  
    `C'est moins !`
- Quand l’utilisateur trouve le bon nombre, afficher :  
  `Bravo, vous avez trouvé !`

<details>
<summary>💡 Aide : Génération du nombre aléatoire</summary>

Pour générer un nombre aléatoire en Python, on peut utiliser :

```python
import random
nombre_secret = random.randint(1, 10)
```

👉 Cette partie peut être copiée telle quelle.

</details>

---

## 🎁 Bonus

1. **Compter le nombre de tentatives**
   - À chaque proposition, le compteur augmente
   - À la fin du jeu, afficher le nombre de tentatives

2. **Permettre de relancer une partie**
   - À la fin du jeu, demander à l’utilisateur s’il souhaite rejouer
   - Si la réponse est `"oui"`, une nouvelle partie démarre
   - Sinon, le programme s’arrête

