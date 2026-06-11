"""
Interface graphique du jeu Awalé avec Tkinter
"""

import tkinter as tk
from tkinter import messagebox

from awale_game import Awale
from human import Human
from stupid_bot import StupidBot
from minmax import MinMax
from mcts import MCTS
from greedy_bot import GreedyBot


class InterfaceAwale:

    def __init__(self, fenetre):

        self.fenetre = fenetre
        self.fenetre.title("Jeu Awalé")
        self.fenetre.geometry("900x600")

        self.jeu = Awale()

        self.joueur_0 = None
        self.joueur_1 = None

        self.partie_active = False

        self.toile_plateau = None
        self.etiquette_info = None

        self._creer_menu()
        self._creer_plateau()

    def _creer_menu(self):

        cadre = tk.Frame(self.fenetre)
        cadre.pack(fill=tk.X, padx=10, pady=10)

        tk.Label(
            cadre,
            text="Joueur 0",
            font=("Arial", 12)
        ).pack(side=tk.LEFT)

        self.variable_joueur_0 = tk.StringVar(value="Humain")

        menu_j0 = tk.OptionMenu(
            cadre,
            self.variable_joueur_0,
            "Humain",
            "Bot Stupide",
            "Bot Glouton",
            "MinMax H1",
            "MinMax H2",
            "MCTS"
        )

        menu_j0.pack(side=tk.LEFT, padx=5)

        tk.Label(
            cadre,
            text="Joueur 1",
            font=("Arial", 12)
        ).pack(side=tk.LEFT, padx=(20, 0))

        self.variable_joueur_1 = tk.StringVar(value="Bot Stupide")

        menu_j1 = tk.OptionMenu(
            cadre,
            self.variable_joueur_1,
            "Humain",
            "Bot Stupide",
            "Bot Glouton",
            "MinMax H1",
            "MinMax H2",
            "MCTS"
        )

        menu_j1.pack(side=tk.LEFT, padx=5)

        tk.Button(
            cadre,
            text="Lancer Partie",
            command=self._demarrer_partie
        ).pack(side=tk.LEFT, padx=20)

        tk.Button(
            cadre,
            text="Réinitialiser",
            command=self._reinitialiser_partie
        ).pack(side=tk.LEFT)

    def _creer_plateau(self):

        cadre_toile = tk.Frame(self.fenetre)
        cadre_toile.pack(fill=tk.BOTH, expand=True)

        self.toile_plateau = tk.Canvas(
            cadre_toile,
            bg="wheat"
        )

        self.toile_plateau.pack(
            fill=tk.BOTH,
            expand=True,
            padx=10,
            pady=10
        )

        self.toile_plateau.bind(
            "<Button-1>",
            self._quand_clic_sur_toile
        )

        self.etiquette_info = tk.Label(
            self.fenetre,
            text="Cliquez sur lancer partie",
            font=("Arial", 12)
        )

        self.etiquette_info.pack(pady=10)

    def _creer_joueur(self, type_joueur):

        if type_joueur == "Humain":
            return Human(self.jeu)

        elif type_joueur == "Bot Stupide":
            return StupidBot(self.jeu)

        elif type_joueur == "Bot Glouton":
            return GreedyBot(self.jeu)

        elif type_joueur == "MinMax H1":
            return MinMax(
                self.jeu,
                profondeur=4,
                id_heuristique=1
            )

        elif type_joueur == "MinMax H2":
            return MinMax(
                self.jeu,
                profondeur=4,
                id_heuristique=2
            )

        elif type_joueur == "MCTS":
            return MCTS(
                self.jeu,
                iterations_max=300
            )

        return StupidBot(self.jeu)

    def _demarrer_partie(self):

        self.jeu = Awale()

        self.joueur_0 = self._creer_joueur(
            self.variable_joueur_0.get()
        )

        self.joueur_1 = self._creer_joueur(
            self.variable_joueur_1.get()
        )

        self.partie_active = True

        self._mettre_a_jour_affichage()

        self._jouer_tour()

    def _jouer_tour(self):

        if not self.partie_active:
            return

        if self.jeu.est_terminee():

            self._terminer_partie()
            return

        joueur_actuel = self.jeu.obtenir_joueur_actuel()

        joueur = (
            self.joueur_0
            if joueur_actuel == 0
            else self.joueur_1
        )

        if isinstance(joueur, Human):

            self.etiquette_info.config(
                text=f"Joueur {joueur_actuel} : cliquez sur une case"
            )

            return

        coup = joueur.obtenir_coup()

        if coup is not None:

            self.jeu.jouer_coup(coup)

            self._mettre_a_jour_affichage()

            self.fenetre.after(
                700,
                self._jouer_tour
            )

    def _quand_clic_sur_toile(self, evenement):

        if not self.partie_active:
            return

        joueur_actuel = self.jeu.obtenir_joueur_actuel()

        joueur = (
            self.joueur_0
            if joueur_actuel == 0
            else self.joueur_1
        )

        if not isinstance(joueur, Human):
            return

        largeur = self.toile_plateau.winfo_width()
        hauteur = self.toile_plateau.winfo_height()

        largeur_case = largeur / 7

        # Ligne du haut
        if evenement.y < hauteur / 2:

            if joueur_actuel != 1:
                return

            index = int(evenement.x / largeur_case)

            if 0 <= index <= 5:

                vraie_case = 6 + index

                if vraie_case in self.jeu.obtenir_coups_legaux():

                    self.jeu.jouer_coup(vraie_case)

                    self._mettre_a_jour_affichage()

                    self.fenetre.after(
                        300,
                        self._jouer_tour
                    )

        # Ligne du bas
        else:

            if joueur_actuel != 0:
                return

            index = int(evenement.x / largeur_case)

            if 0 <= index <= 5:

                vraie_case = index

                if vraie_case in self.jeu.obtenir_coups_legaux():

                    self.jeu.jouer_coup(vraie_case)

                    self._mettre_a_jour_affichage()

                    self.fenetre.after(
                        300,
                        self._jouer_tour
                    )

    def _mettre_a_jour_affichage(self):

        self.toile_plateau.delete("all")

        plateau = self.jeu.obtenir_etat_plateau()

        scores = self.jeu.obtenir_scores()

        largeur = self.toile_plateau.winfo_width()
        hauteur = self.toile_plateau.winfo_height()

        if largeur < 100:
            largeur = 800

        if hauteur < 100:
            hauteur = 400

        largeur_case = largeur / 7

        # Dessin joueur 1
        for i in range(6):

            x = i * largeur_case + largeur_case / 2

            y = hauteur / 3

            self._dessiner_case(
                x,
                y,
                plateau[6 + i],
                6 + i
            )

        # Dessin joueur 0
        for i in range(6):

            x = i * largeur_case + largeur_case / 2

            y = hauteur - hauteur / 3

            self._dessiner_case(
                x,
                y,
                plateau[i],
                i
            )

        # Grenier joueur 0
        self._dessiner_grenier(
            largeur - 70,
            3 * hauteur / 4,
            scores[0],
            "J0"
        )

        # Grenier joueur 1
        self._dessiner_grenier(
            largeur - 70,
            hauteur / 4,
            scores[1],
            "J1"
        )

        joueur = self.jeu.obtenir_joueur_actuel()

        self.etiquette_info.config(
            text=f"Tour Joueur {joueur} | Score J0: {scores[0]} | Score J1: {scores[1]}"
        )

    def _dessiner_case(self, x, y, graines, numero):

        rayon = 35

        self.toile_plateau.create_oval(
            x - rayon,
            y - rayon,
            x + rayon,
            y + rayon,
            fill="lightblue",
            width=2
        )

        self.toile_plateau.create_text(
            x,
            y,
            text=str(graines),
            font=("Arial", 16, "bold")
        )

        self.toile_plateau.create_text(
            x,
            y + 50,
            text=f"Case {numero}",
            font=("Arial", 10)
        )

    def _dessiner_grenier(self, x, y, score, texte):

        self.toile_plateau.create_rectangle(
            x - 40,
            y - 70,
            x + 40,
            y + 70,
            fill="gold",
            width=3
        )

        self.toile_plateau.create_text(
            x,
            y,
            text=f"{texte}\n{score}",
            font=("Arial", 14, "bold")
        )

    def _terminer_partie(self):

        self.partie_active = False

        gagnant = self.jeu.obtenir_gagnant()

        if gagnant == -1:

            texte = "Égalité"

        else:

            texte = f"Le joueur {gagnant} gagne"

        messagebox.showinfo(
            "Fin de partie",
            texte
        )

        self._mettre_a_jour_affichage()

    def _reinitialiser_partie(self):

        self.jeu.reinitialiser()

        self.partie_active = False

        self._mettre_a_jour_affichage()


if __name__ == "__main__":

    racine = tk.Tk()

    interface = InterfaceAwale(racine)

    racine.mainloop()