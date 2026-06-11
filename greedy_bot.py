"""
Classe GreedyBot
Stratégie gloutonne simple
"""


class GreedyBot:

    """
    Bot utilisant une stratégie gloutonne
    Joue le coup qui donne le meilleur gain immédiat
    """

    def __init__(self, awale):

        self.jeu = awale

    def obtenir_coup(self):

        coups_legaux = self.jeu.obtenir_coups_legaux()

        if not coups_legaux:
            return None

        meilleur_coup = None

        meilleur_gain = -1

        joueur = self.jeu.joueur_actuel

        # Tester chaque coup
        for coup in coups_legaux:

            copie_jeu = self._copier_jeu()

            # Score avant
            score_avant = copie_jeu.scores[joueur]

            # Jouer coup
            copie_jeu.jouer_coup(coup)

            # Score après
            score_apres = copie_jeu.scores[joueur]

            gain = score_apres - score_avant

            # Garder meilleur coup
            if gain > meilleur_gain:

                meilleur_gain = gain

                meilleur_coup = coup

        # Sécurité
        if meilleur_coup is None:

            meilleur_coup = coups_legaux[0]

        return meilleur_coup

    def _copier_jeu(self):

        from awale_game import Awale

        nouveau_jeu = Awale()

        nouveau_jeu.plateau = self.jeu.plateau.copy()

        nouveau_jeu.scores = self.jeu.scores.copy()

        nouveau_jeu.joueur_actuel = self.jeu.joueur_actuel

        nouveau_jeu.partie_terminee = self.jeu.partie_terminee

        nouveau_jeu.gagnant = self.jeu.gagnant

        return nouveau_jeu