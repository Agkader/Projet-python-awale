"""
Classe Human
Joueur humain contrôlé via l'interface graphique
"""

class Human:
    """
    Représente un joueur humain.

    Le joueur choisit un coup avec la souris
    dans l'interface graphique Tkinter.
    """

    def __init__(self, awale):
        """
        Initialise le joueur humain

            awale: Instance du jeu Awalé
        """

        # Référence vers le jeu
        self.jeu = awale

        # Coup actuellement sélectionné
        self.coup_selectionne = None

    def obtenir_coup(self):
        """
        Retourne le coup sélectionné.

        Cette méthode est appelée par la boucle
        principale du jeu.

        Returns:
            Index de la case choisie
        """

        # Sauvegarder le coup choisi
        coup = self.coup_selectionne

        # Réinitialiser immédiatement
        # pour éviter qu'un même coup
        # soit rejoué plusieurs fois
        self.coup_selectionne = None

        return coup

    def donner_coup(self, position):
        """
        Définit le coup sélectionné par le joueur.

        Cette méthode est appelée lorsqu'un clic
        souris est détecté dans l'interface.

        Returns:
            True si le coup est valide
            False sinon
        """

        # Vérifier que le coup est légal
        if position in self.jeu.obtenir_coups_legaux():

            # Sauvegarder le coup
            self.coup_selectionne = position

            return True

        # Coup invalide
        return False

    def reinitialiser_coup(self):
        
      #  Réinitialise le coup sélectionné.

        self.coup_selectionne = None

    def coup_est_selectionne(self):
        
        #  Vérifie si un coup a été choisi.

        return self.coup_selectionne is not None