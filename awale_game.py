"""
Classe Awale
Gestion complète du jeu Awalé
"""


class Awale:
    """
    Représente une partie complète d'Awalé.

    Le plateau contient :
    - 12 cases
    - 6 cases pour chaque joueur

    Joueur 0 :
    cases 0 à 5

    Joueur 1 :
    cases 6 à 11
    """

    def __init__(self):
        """
        Initialise une nouvelle partie.
        """

        # Plateau de jeu
        # Chaque case commence avec 4 graines
        self.plateau = [4] * 12

        # Scores des joueurs
        # scores[0] -> joueur 0
        # scores[1] -> joueur 1
        self.scores = [0, 0]

        # Joueur qui doit jouer
        self.joueur_actuel = 0

        # Etat de la partie
        self.partie_terminee = False

        # Gagnant :
        # 0 -> joueur 0
        # 1 -> joueur 1
        # -1 -> égalité
        self.gagnant = None

    def obtenir_etat_plateau(self):
        """
        Retourne une copie du plateau.
        """

        return self.plateau.copy()

    def obtenir_scores(self):
        """
        Retourne les scores des joueurs.
        """

        return self.scores.copy()

    def obtenir_joueur_actuel(self):
        """
        Retourne le joueur actuel.
        """

        return self.joueur_actuel

    def est_terminee(self):
        """
        Vérifie si la partie est terminée.
        """

        return self.partie_terminee

    def obtenir_gagnant(self):
        """
        Retourne le gagnant.
        """

        return self.gagnant

    def obtenir_coups_legaux(self):
        """
        Retourne les coups possibles
        pour le joueur actuel.
        """

        # Joueur 0
        if self.joueur_actuel == 0:

            return [
                i for i in range(0, 6)
                if self.plateau[i] > 0
            ]

        # Joueur 1
        else:

            return [
                i for i in range(6, 12)
                if self.plateau[i] > 0
            ]

    def jouer_coup(self, position):
        """
        Joue un coup sur la position donnée.

        Retourne :
        True si le coup a été joué.
        False sinon.
        """

        # Vérifier si le coup est légal
        if position not in self.obtenir_coups_legaux():

            return False

        # Nombre de graines à distribuer
        graines = self.plateau[position]

        # Vider la case choisie
        self.plateau[position] = 0

        # Position actuelle
        index = position

        # Distribution des graines
        while graines > 0:

            # Avancer d'une case
            index = (index + 1) % 12

            # Ne pas remettre une graine
            # dans la case de départ
            if index != position:

                self.plateau[index] += 1

                graines -= 1

        # Appliquer les captures
        self._appliquer_captures(index)

        # Vérifier si la partie est terminée
        self._verifier_fin_partie()

        # Changer de joueur
        if not self.partie_terminee:

            self.joueur_actuel = 1 - self.joueur_actuel

        return True

    def _appliquer_captures(self, dernier_index):
        """
        Applique les captures.

        Une case est capturée si :
        - elle appartient à l'adversaire
        - elle contient 2 ou 3 graines
        """

        # Joueur 0 capture
        # dans les cases du joueur 1
        if self.joueur_actuel == 0:

            if not (6 <= dernier_index <= 11):

                return

        # Joueur 1 capture
        # dans les cases du joueur 0
        else:

            if not (0 <= dernier_index <= 5):

                return

        # Capture en cascade
        while True:

            # Capture si 2 ou 3 graines
            if self.plateau[dernier_index] in [2, 3]:

                # Ajouter au score
                self.scores[self.joueur_actuel] += (
                    self.plateau[dernier_index]
                )

                # Vider la case
                self.plateau[dernier_index] = 0

                # Reculer d'une case
                dernier_index = (
                    (dernier_index - 1) % 12
                )

            else:

                break

    def _verifier_fin_partie(self):
        
       #   Vérifie si la partie est terminée.
       

        # Vérifier si joueur 0 peut jouer
        joueur0_peut_jouer = any(
            self.plateau[i] > 0
            for i in range(0, 6)
        )

        # Vérifier si joueur 1 peut jouer
        joueur1_peut_jouer = any(
            self.plateau[i] > 0
            for i in range(6, 12)
        )

        # Fin si un joueur ne peut plus jouer
        if (
            not joueur0_peut_jouer
            or not joueur1_peut_jouer
        ):

            self._terminer_partie()

        # Fin si un joueur atteint 25 points
        elif (
            self.scores[0] >= 25
            or self.scores[1] >= 25
        ):

            self._terminer_partie()

    def _terminer_partie(self):
        
       #   Termine la partie.
        

        self.partie_terminee = True

        # Ajouter les graines restantes
        # aux scores
        self.scores[0] += sum(
            self.plateau[0:6]
        )

        self.scores[1] += sum(
            self.plateau[6:12]
        )

        # Vider le plateau
        for i in range(12):

            self.plateau[i] = 0

        # Déterminer le gagnant
        if self.scores[0] > self.scores[1]:

            self.gagnant = 0

        elif self.scores[1] > self.scores[0]:

            self.gagnant = 1

        else:

            self.gagnant = -1

    def reinitialiser(self):
    
     #   Réinitialise la partie.
       

        self.__init__()

    def copier(self):
        
      #  Crée une copie complète du jeu.


        copie = Awale()

        copie.plateau = self.plateau.copy()

        copie.scores = self.scores.copy()

        copie.joueur_actuel = self.joueur_actuel

        copie.partie_terminee = self.partie_terminee

        copie.gagnant = self.gagnant

        return copie