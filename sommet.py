"""
Classe Sommet
Nœud de l'arbre MCTS
"""

import math


class Sommet:
    """
    Représente un nœud dans l'arbre MCTS.

    Chaque sommet contient :
    - un état du jeu
    - un parent
    - les enfants
    - les statistiques de visites et victoires
    """

    def __init__(
        self,
        etat_jeu=None,
        parent=None,
        coup=None
    ):
        """
        Initialise un sommet.

        Paramètres :
        etat_jeu : état actuel du jeu
        parent : sommet parent
        coup : coup joué pour arriver ici
        """

        # Etat du jeu dans ce nœud
        self.etat_jeu = etat_jeu

        # Parent du nœud
        self.parent = parent

        # Coup joué pour arriver à ce sommet
        self.coup = coup

        # Dictionnaire des enfants
        # Format :
        # {coup : sommet}
        self.enfants = {}

        # Nombre total de visites
        self.visites = 0

        # Score total obtenu
        self.score = 0

        # Coups encore jamais explorés
        self.coups_non_tentes = None

    def obtenir_coups_non_tentes(self):
        """
        Retourne les coups non encore testés.
        """

        # Initialisation lors du premier appel
        if self.coups_non_tentes is None:

            self.coups_non_tentes = (
                self.etat_jeu.obtenir_coups_legaux()
            )

        return self.coups_non_tentes

    def selectionner_enfant(self, c=1.41):
        """
        Sélectionne le meilleur enfant
        avec la formule UCB1.

        """

        # Aucun enfant
        if not self.enfants:

            return None

        meilleur_enfant = None

        meilleure_valeur = float("-inf")

        # Tester chaque enfant
        for enfant in self.enfants.values():

            # Partie exploitation
            # Favorise les bons résultats
            exploitation = (
                enfant.score /
                (enfant.visites + 1)
            )

            # Partie exploration
            # Favorise les nœuds peu visités
            exploration = c * math.sqrt(
                math.log(self.visites + 1)
                /
                (enfant.visites + 1)
            )

            # Formule UCB1 complète
            valeur_ucb = (
                exploitation + exploration
            )

            # Garder le meilleur enfant
            if valeur_ucb > meilleure_valeur:

                meilleure_valeur = valeur_ucb

                meilleur_enfant = enfant

        return meilleur_enfant

    def expansion(
        self,
        coup,
        nouvel_etat_jeu
    ):
        """
        Crée un nouvel enfant.
        
        nouvel_etat_jeu : état du jeu après le coup
        """

        # Création du nouvel enfant
        enfant = Sommet(
            nouvel_etat_jeu,
            self,
            coup
        )

        # Ajouter l'enfant dans le dictionnaire
        self.enfants[coup] = enfant

        # Retirer le coup des coups non testés
        if (
            self.coups_non_tentes is not None
            and coup in self.coups_non_tentes
        ):

            self.coups_non_tentes.remove(coup)

        return enfant

    def mettre_a_jour(self, resultat):
        """
        Met à jour les statistiques du nœud.
        """

        # Ajouter une visite
        self.visites += 1

        # Ajouter le score obtenu
        self.score += resultat

    def obtenir_taux_victoire(self):
        
       # Retourne le taux de victoire.
        
        # Eviter division par zéro
        if self.visites == 0:

            return 0

        return self.score / self.visites

    def est_pleinement_developpe(self):
        """
        Vérifie si tous les coups
        ont déjà été explorés.
        """

        return (
            len(
                self.obtenir_coups_non_tentes()
            ) == 0
        )