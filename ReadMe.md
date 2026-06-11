
---

# AWALÉ - Jeu de stratégie africain

## Description

C'est un jeu d'Awalé (mancala) fait en Python. On peut jouer contre l'ordinateur ou regarder des IA jouer entre elles.

## Comment lancer le jeu

```bash
python gui.py
```

## Choix des joueurs

Dans le menu, on peut choisir pour chaque joueur :

 Type   , Explication 

 Humain : C'est toi qui joue (clic souris) 
 Bot Stupide :  Joue au hasard 
 Bot Glouton : Prend le coup qui rapporte le plus de points tout de suite 
 MinMax H1  : Réfléchit à 6 coups en avance (différence de score) 
 MinMax H2 : Réfléchit à 6 coups en avance (score + mobilité) 
 MCTS : Simule 1000 parties au hasard et choisit le meilleur coup 

## Comment jouer

1. Choisis les deux joueurs dans les menus
2. Clique sur "Lancer la partie"
3. Si c'est ton tour, clique sur une de tes cases (celles du bas)
4. Le jeu affiche les scores et le gagnant à la fin

## Autres fichiers

| Fichier | Commande | Utilité 

| tests.py | `python tests.py` | Vérifie que tout fonctionne 
| tournament.py | `python tournament.py` | Fait jouer les IA entre elles (10 parties par matchup) 

## Structure du projet

```
 awale_game.py      # Les règles du jeu
 human.py           # Joueur humain
 stupid_bot.py      # IA aléatoire
 greedy_bot.py      # IA gloutonne
 minmax.py          # IA MinMax
 mcts.py            # IA MCTS
 sommet.py          # Les nœuds pour MCTS
 gui.py             # Interface graphique
 tests.py           # Tests unitaires
 tournament.py      # Tournoi entre IA
 README.md          # Ce fichier
```

## Règles rapides

- 12 cases (6 chacun) + 1 grenier par joueur
- Chaque case commence avec 4 graines
- On prend toutes les graines d'une case et on les sème une par une
- Si la dernière graine tombe dans une case adverse avec 2 ou 3 graines → on capture
- On capture aussi les cases d'avant si elles ont 2 ou 3 graines
- Si un joueur n'a plus de graines, la partie finit
- Celui qui a le plus de graines dans son grenier gagne

## Bibliothèques nécessaires

- tkinter (normalement déjà installé avec Python)
- random (bibliothèque standard)
- math (bibliothèque standard)
- time (bibliothèque standard)

## Auteur

Abdoul Ganiyou Kader 

## Date

Mai 2026

---

