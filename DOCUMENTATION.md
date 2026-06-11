# DOCUMENTATION DU PROJET AWALÉ

## Mon projet de fin d'année

---

## 1. C'est quoi ce projet ?

J'ai fait un jeu d'Awalé (jeu africain de graines) en Python. On peut jouer contre l'ordinateur ou regarder des IA jouer entre elles.

---

## 2. Structure du plateau

Le plateau c'est une liste de 14 nombres :

| Index | 0 à 5         |     6      |       7 à 12   | 13         |

| Rôle  | Cases Joueur 1| Grenier J1 | Cases Joueur 2 | Grenier J2 |

Au début : chaque case a 4 graines, les greniers sont vides.

```python
        # 12 cases de jeu
        self.plateau = [4] * 12

        # Scores des joueurs
        self.scores = [0, 0]
```

---

## 3. Les classes du projet

### 3.1 `Awale` (awale_game.py)

C'est le jeu lui-même. Il contient les règles.

**Principales méthodes :**

| Méthode | Ce qu'elle fait |
|---------|-----------------|
| `obtenir_coups_legaux()` | Donne la liste des cases qu'on peut jouer |
| `jouer_coup(position)` | Joue le coup (ramasse les graines, les sème, capture) |
| `est_terminee()` | Vérifie si la partie est finie |
| `obtenir_gagnant()` | Donne le gagnant (0, 1 ou -1 pour égalité) |

---

### 3.2 `Human` (human.py)

Pour qu'un vrai joueur joue.

- `obtenir_coup()` → retourne la case que l'humain a cliquée
- `donner_coup(position)` → l'interface appelle ça quand on clique

---

### 3.3 `StupidBot` (stupid_bot.py)

L'IA la plus bête : elle joue au hasard.

```python
def obtenir_coup(self):
    coups = self.jeu.obtenir_coups_legaux()
    return random.choice(coups)
```

---

### 3.4 `GreedyBot` (greedy_bot.py)

Il réfléchit un peu : il choisit le coup qui lui rapporte le plus de points tout de suite.

**Comment ça marche :**
1. Pour chaque coup possible, il simule ce coup sur une copie
2. Il calcule combien de points il gagne
3. Il prend le coup qui donne le plus de points

---

### 3.5 `MinMax` (minmax.py)

L'IA qui réfléchit à plusieurs coups en avance (profondeur 6).

**Principe :**
- Mon tour : je choisis le coup qui me donne le meilleur score
- Tour adverse : il va choisir le coup qui me donne le pire score

**Élagage alpha-bêta :** une optimisation pour ne pas explorer tous les coups inutiles.

**Deux heuristiques :**
- Heuristique 1 : juste la différence des scores
- Heuristique 2 : différence des scores + bonus pour le nombre de coups possibles

---

### 3.6 `MCTS` (mcts.py)

L'IA qui simule des parties au hasard.

**Les 4 étapes :**
1. **Sélection** : on descend dans l'arbre en choisissant les meilleurs nœuds (formule UCB1)
2. **Expansion** : on ajoute un nouveau coup qu'on a pas encore testé
3. **Simulation** : on joue au hasard jusqu'à la fin de la partie
4. **Rétropropagation** : on remonte le résultat (victoire ou défaite) dans l'arbre

**Paramètres :** 1000 simulations par défaut

---

### 3.7 `Sommet` (sommet.py)

Un nœud dans l'arbre du MCTS. Chaque sommet contient :
- `etat_jeu` : le plateau à ce moment
- `enfants` : les coups possibles après
- `visites` : combien de fois on est passé par là
- `score` : combien de victoires

**Formule UCB1 :**
```
valeur = (victoires/visites) + 1.41 × √(ln(visites_parent)/visites_enfant)
```

---

### 3.8 `InterfaceAwalé` (gui.py)

L'interface graphique avec Tkinter.

**Ce qu'elle fait :**
- Affiche le plateau avec des cercles pour les cases
- Menu pour choisir les joueurs (Humain, BotStupide, BotGlouton, MinMax, MCTS)
- Détecte les clics souris pour l'humain
- Boutons "Lancer la partie" et "Réinitialiser"

---

### 3.9 `LanceurParties` (statistics.py)

Pour faire jouer les IA entre elles sans affichage.

**Tournoi :** 10 parties entre chaque paire de joueurs.

**Joueurs :**
- Bot Stupide
- Bot Glouton
- MinMax H1
- MinMax H2
- MCTS

---

## 4. Comment lancer le jeu

| Commande | Ce que ça fait |
|----------|----------------|
| `python gui.py` | Lance l'interface graphique |
| `python tests.py` | Lance les tests unitaires |
| `python tournament.py` | Lance le tournoi entre IA |

---

## 5. Règles du jeu (rappel)

- Chaque joueur a 6 cases devant lui avec 4 graines au début
- On prend toutes les graines d'une case et on les sème une par une
- Si la dernière graine tombe dans une case adverse qui a 2 ou 3 graines → on capture
- On capture aussi toutes les cases adverses avant qui ont 2 ou 3 graines
- Si un joueur n'a plus de graines, la partie finit
- Le gagnant est celui qui a le plus de graines dans son grenier

---

## 6. Difficultés rencontrées

1. **Les captures en cascade** : c'était compliqué à coder. Il faut capturer plusieurs cases d'affilée.
2. **L'élagage alpha-bêta** : comprendre quand couper les branches inutiles.
3. **MCTS** : la formule UCB1 est difficile à comprendre au début.
4. **Les copies du jeu** : il faut bien copier le plateau pour les simulations, sinon le jeu original est modifié.

---

## 7. Ce que j'ai appris

- La récursivité avec MinMax
- Les arbres de recherche avec MCTS
- Faire une interface graphique avec Tkinter
- Les tests unitaires avec assert
- La différence entre exploration et exploitation

---

## 8. Améliorations possibles

- Ajouter plus d'heuristiques pour MinMax
- Changer la politique de simulation de MCTS (utiliser MinMax au lieu du hasard)
- Sauvegarder les statistiques dans un fichier
- Ajouter un mode "partie rapide" sans animation

---

*Documentation rédigée par* : Abdoul Ganiyou Kader 
*Date*: Mai 2026
Version : 5.0