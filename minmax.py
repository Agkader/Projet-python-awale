"""
Classe MinMax
Algorithme MinMax avec élagage alpha-bêta
"""

from awale_game import Awale


class MinMax:
    """
    Joueur utilisant l'algorithme MinMax.

    L'algorithme teste plusieurs coups à l'avance
    afin de choisir le meilleur mouvement possible.

    L'élagage alpha-bêta permet d'éviter
    des calculs inutiles et accélère l'algorithme.
    """

    def __init__(self, awale, profondeur=4, id_heuristique=1):
        
      
        # Référence vers le jeu
        self.jeu = awale

        # Profondeur maximale de recherche
        self.profondeur = profondeur

        # Numéro de l'heuristique
        self.id_heuristique = id_heuristique

    def obtenir_coup(self):
        
      #  Retourne le meilleur coup possible.

        meilleur_coup = None

        meilleure_valeur = float("-inf")

        # Liste des coups possibles
        coups_legaux = self.jeu.obtenir_coups_legaux()

        # Tester chaque coup
        for coup in coups_legaux:

            # Copier le jeu pour faire une simulation
            copie_jeu = self._copier_jeu()

            # Simuler le coup
            copie_jeu.jouer_coup(coup)

            # Évaluer le résultat avec MinMax
            valeur = self._minimax(
                copie_jeu,
                self.profondeur - 1,
                False,
                float("-inf"),
                float("inf")
            )

            # Garder le meilleur coup
            if valeur > meilleure_valeur:

                meilleure_valeur = valeur

                meilleur_coup = coup

        return meilleur_coup

    def _minimax(
        self,
        jeu,
        profondeur,
        est_maximisant,
        alpha,
        beta
    ):
        """
        Fonction récursive MinMax.
        Returns:
            Valeur estimée de la position
        """

        # Arrêt si profondeur atteinte
        # ou partie terminée
        if profondeur == 0 or jeu.est_terminee():

            return self._evaluer(jeu)

        coups_legaux = jeu.obtenir_coups_legaux()

        # Aucun coup possible
        if not coups_legaux:

            return self._evaluer(jeu)

        # Tour du joueur MAX
        if est_maximisant:

            valeur_max = float("-inf")

            for coup in coups_legaux:

                # Copier le jeu
                copie_jeu = self._copier_jeu_depuis_etat(jeu)

                # Simuler le coup
                copie_jeu.jouer_coup(coup)

                # Appel récursif
                valeur = self._minimax(
                    copie_jeu,
                    profondeur - 1,
                    False,
                    alpha,
                    beta
                )

                # Garder la meilleure valeur
                valeur_max = max(valeur_max, valeur)

                # Mise à jour alpha
                alpha = max(alpha, valeur_max)

                # Élagage alpha-bêta
                # Arrêt des calculs inutiles
                if beta <= alpha:
                    break

            return valeur_max

        # Tour du joueur MIN
        else:

            valeur_min = float("inf")

            for coup in coups_legaux:

                # Copier le jeu
                copie_jeu = self._copier_jeu_depuis_etat(jeu)

                # Simuler le coup
                copie_jeu.jouer_coup(coup)

                # Appel récursif
                valeur = self._minimax(
                    copie_jeu,
                    profondeur - 1,
                    True,
                    alpha,
                    beta
                )

                # Garder la plus petite valeur
                valeur_min = min(valeur_min, valeur)

                # Mise à jour beta
                beta = min(beta, valeur_min)

                # Élagage alpha-bêta
                if beta <= alpha:
                    break

            return valeur_min

    def _evaluer(self, jeu):
        
       # Choisit l'heuristique à utiliser.
        

        if self.id_heuristique == 1:

            return self._heuristique_1(jeu)

        return self._heuristique_2(jeu)

    def _heuristique_1(self, jeu):
        """
        Première heuristique.

        Évalue seulement la différence
        entre les scores des joueurs.
        """

        scores = jeu.obtenir_scores()

        score_0 = scores[0]

        score_1 = scores[1]

        return score_0 - score_1

    def _heuristique_2(self, jeu):
        """
        Deuxième heuristique.

        Utilise :
        - les scores
        - la mobilité des joueurs

        La mobilité correspond au nombre
        de coups encore possibles.
        """

        plateau = jeu.obtenir_etat_plateau()

        scores = jeu.obtenir_scores()

        score_0 = scores[0]

        score_1 = scores[1]

        # Nombre de coups possibles joueur 0
        coups_0 = sum(
            1 for i in range(0, 6)
            if plateau[i] > 0
        )

        # Nombre de coups possibles joueur 1
        coups_1 = sum(
            1 for i in range(6, 12)
            if plateau[i] > 0
        )

        # Différence des scores
        difference = score_0 - score_1

        # Bonus de mobilité
        mobilite = (coups_0 - coups_1) * 2

        return difference + mobilite

    def _copier_jeu(self):
        
      #  Crée une copie complète du jeu actuel.

        nouveau_jeu = Awale()

        nouveau_jeu.plateau = self.jeu.plateau.copy()

        nouveau_jeu.scores = self.jeu.scores.copy()

        nouveau_jeu.joueur_actuel = self.jeu.joueur_actuel

        nouveau_jeu.partie_terminee = self.jeu.partie_terminee

        nouveau_jeu.gagnant = self.jeu.gagnant

        return nouveau_jeu

    def _copier_jeu_depuis_etat(self, jeu):
        
       # Copie un état de jeu donné.
        

        nouveau_jeu = Awale()

        nouveau_jeu.plateau = jeu.plateau.copy()

        nouveau_jeu.scores = jeu.scores.copy()

        nouveau_jeu.joueur_actuel = jeu.joueur_actuel

        nouveau_jeu.partie_terminee = jeu.partie_terminee

        nouveau_jeu.gagnant = jeu.gagnant

        return nouveau_jeu