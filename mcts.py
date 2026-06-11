"""
Classe MCTS
Algorithme Monte Carlo Tree Search
"""

from awale_game import Awale
from sommet import Sommet

import random
import time


class MCTS:
    """
    Joueur utilisant l'algorithme MCTS.

    MCTS signifie Monte Carlo Tree Search.

    L'algorithme simule de nombreuses parties
    aléatoires afin de choisir le meilleur coup.
    """

    def __init__(
        self,
        awale,
        iterations_max=500,
        temps_max=None,
        temperature=1.0
    ):


        # Référence vers le jeu
        self.jeu = awale

        # Nombre maximal d'itérations
        self.iterations_max = iterations_max

        # Temps maximal de calcul
        self.temps_max = temps_max

        # Température
        self.temperature = temperature

    def obtenir_coup(self):
        """
        Retourne le meilleur coup trouvé par MCTS.

        L'algorithme utilise 4 étapes :
        1. Sélection
        2. Expansion
        3. Simulation
        4. Rétropropagation
        """

        # Création du nœud racine
        racine = Sommet(
            self._copier_jeu(self.jeu)
        )

        temps_debut = time.time()

        iteration = 0

        # Boucle principale MCTS
        while iteration < self.iterations_max:

            # Vérification du temps maximal
            if self.temps_max is not None:

                temps_ecoule = time.time() - temps_debut

                if temps_ecoule >= self.temps_max:
                    break

            iteration += 1

         
            # 1. SÉLECTION
            # Descendre dans l'arbre
          
            feuille = self._selectionner(racine)

           
            # 2. EXPANSION
            # Ajouter un nouvel enfant
         
            if not feuille.etat_jeu.est_terminee():

                feuille = self._expansion(feuille)

            # 3. SIMULATION
            # Jouer une partie aléatoire
      
            resultat = self._simuler(feuille.etat_jeu)

          
            # 4. RÉTROPROPAGATION
            # Mettre à jour les statistiques
        
            self._retropropager(feuille, resultat)

        # Retourner le meilleur coup trouvé
        return self._meilleur_coup(racine)

    def _selectionner(self, noeud):
        """
        Phase de sélection.

        Descend dans l'arbre jusqu'à trouver
        un nœud non complètement développé.
        """

        while (
            noeud.est_pleinement_developpe()
            and noeud.enfants
        ):

            # Arrêt si partie terminée
            if noeud.etat_jeu.est_terminee():

                return noeud

            # Choisir le meilleur enfant
            # avec la formule UCB1
            noeud = noeud.selectionner_enfant(
                c=1.41
            )

        return noeud

    def _expansion(self, noeud):
        """
        Phase d'expansion.

        Ajoute un nouvel enfant dans l'arbre.
        """

        # Coups encore non testés
        coups_non_tentes = (
            noeud.obtenir_coups_non_tentes()
        )

        # Aucun coup disponible
        if not coups_non_tentes:

            return noeud

        # Choisir un coup aléatoire
        coup = random.choice(coups_non_tentes)

        # Copier le jeu
        nouveau_jeu = self._copier_jeu(
            noeud.etat_jeu
        )

        # Jouer le coup
        nouveau_jeu.jouer_coup(coup)

        # Créer un nouvel enfant
        enfant = noeud.expansion(
            coup,
            nouveau_jeu
        )

        return enfant

    def _simuler(self, jeu):
        """
        Phase de simulation.

        Simule une partie aléatoire
        jusqu'à la fin du jeu.
        """

        # Copier le jeu
        copie_jeu = self._copier_jeu(jeu)

        # Jouer aléatoirement
        while not copie_jeu.est_terminee():

            coups_legaux = (
                copie_jeu.obtenir_coups_legaux()
            )

            # Aucun coup possible
            if not coups_legaux:
                break

            # Coup aléatoire
            coup = random.choice(coups_legaux)

            copie_jeu.jouer_coup(coup)

        # Récupérer les scores finaux
        scores = copie_jeu.obtenir_scores()

        score_0 = scores[0]

        score_1 = scores[1]

        # Déterminer le résultat
        if score_0 > score_1:

            return 1

        elif score_1 > score_0:

            return -1

        # Match nul
        return 0

    def _retropropager(self, noeud, resultat):
        """
        Phase de rétropropagation.

        Met à jour les statistiques
        des nœuds parents.
        """

        while noeud is not None:

            # Mise à jour du sommet
            noeud.mettre_a_jour(resultat)

            # Remonter dans l'arbre
            noeud = noeud.parent

    def _meilleur_coup(self, racine):
        """
        Retourne le meilleur coup trouvé.

        Le meilleur coup correspond
        au nœud le plus visité.
        """

        # Aucun enfant
        if not racine.enfants:

            return None

        # Sélection du nœud
        # ayant le plus de visites
        meilleur_enfant = max(
            racine.enfants.values(),
            key=lambda enfant: enfant.visites
        )

        return meilleur_enfant.coup

    def _copier_jeu(self, jeu):
        
       # Crée une copie complète du jeu.

        nouveau_jeu = Awale()

        nouveau_jeu.plateau = jeu.plateau.copy()

        nouveau_jeu.scores = jeu.scores.copy()

        nouveau_jeu.joueur_actuel = jeu.joueur_actuel

        nouveau_jeu.partie_terminee = (
            jeu.partie_terminee
        )

        nouveau_jeu.gagnant = jeu.gagnant

        return nouveau_jeu