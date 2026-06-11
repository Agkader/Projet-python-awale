"""
Script de statistiques
Tournoi automatique entre IA
"""

from awale_game import Awale

from stupid_bot import StupidBot
from greedy_bot import GreedyBot
from minmax import MinMax
from mcts import MCTS


class LanceurParties:
    """
    Classe qui gère l'exécution de parties automatiques
    et les tournois entre différentes IA
    """

    def __init__(self):
        
      #  Initialise le lanceur de parties    
        pass

    def jouer_partie(
        self,
        joueur_0,
        joueur_1,
        verbeux=False
    ):
        """
        Joue une seule partie entre deux joueurs
        
        Args:
            joueur_0: Premier joueur (commence la partie)
            joueur_1: Deuxième joueur
            verbeux: Affiche les détails des coups si True
        
        Returns:
            Tuple (gagnant, score_joueur_0, score_joueur_1)
        """
        awale = Awale()

        # Donner le même jeu aux deux joueurs
        joueur_0.jeu = awale
        joueur_1.jeu = awale

        nombre_coups = 0

        limite = 200  # Évite les boucles infinies

        while (
            not awale.est_terminee()
            and nombre_coups < limite
        ):
             # Déterminer le joueur actuel
            joueur_actuel = (
                awale.obtenir_joueur_actuel()
            )

            if joueur_actuel == 0:

                joueur = joueur_0

            else:

                joueur = joueur_1

            coup = joueur.obtenir_coup()

            if coup is None:
                break

            awale.jouer_coup(coup)

            nombre_coups += 1

            if verbeux:

                scores = awale.obtenir_scores()

                print(
                    f"Coup {nombre_coups} | "
                    f"Joueur {joueur_actuel} joue {coup} | "
                    f"Scores : "
                    f"J0={scores[0]} "
                    f"J1={scores[1]}"
                )

        # Résultats finaux
        scores = awale.obtenir_scores()

        score_0 = scores[0]

        score_1 = scores[1]

        if score_0 > score_1:

            gagnant = 0

        elif score_1 > score_0:

            gagnant = 1

        else:

            gagnant = -1  # Égalité

        return gagnant, score_0, score_1

    def lancer_tournoi(
        self,
        nb_parties=20
    ):
        """
        Lance un tournoi entre toutes les IA configurées
        
        Returns:
            Dictionnaire des résultats du tournoi
        """
        # Configuration des joueurs participants
        configurations = [

            (
                "Stupid Bot",
                lambda: StupidBot(Awale())
            ),

            (
                "Greedy Bot",
                lambda: GreedyBot(Awale())
            ),

            (
                "MinMax H1",
                lambda: MinMax(
                    Awale(),
                    profondeur=4,
                    id_heuristique=1
                )
            ),

            (
                "MinMax H2",
                lambda: MinMax(
                    Awale(),
                    profondeur=4,
                    id_heuristique=2
                )
            ),

            (
                "MCTS",
                lambda: MCTS(
                    Awale(),
                    iterations_max=300
                )
            )
        ]

        resultats = {}

        # Parcourir toutes les paires de joueurs différentes
        for i, (
            nom_0,
            creation_0
        ) in enumerate(configurations):

            for j, (
                nom_1,
                creation_1
            ) in enumerate(configurations):

                if i >= j:
                    continue  # Évite les doublons et les mêmes joueurs

                cle = f"{nom_0} vs {nom_1}"

                resultats[cle] = {

                    "victoires_j0": 0,

                    "victoires_j1": 0,

                    "nuls": 0,

                    "total": nb_parties
                }

                print("\n" + "=" * 50)

                print(cle)

                print("=" * 50)

                # Jouer le nombre de parties demandé
                for numero in range(nb_parties):

                    joueur_0 = creation_0()

                    joueur_1 = creation_1()

                    gagnant, score_0, score_1 = (
                        self.jouer_partie(
                            joueur_0,
                            joueur_1
                        )
                    )

                    if gagnant == 0:

                        resultats[cle][
                            "victoires_j0"
                        ] += 1

                    elif gagnant == 1:

                        resultats[cle][
                            "victoires_j1"
                        ] += 1

                    else:

                        resultats[cle][
                            "nuls"
                        ] += 1

                    # Afficher la progression toutes les 5 parties
                    if (numero + 1) % 5 == 0:

                        print(
                            f"{numero + 1}"
                            f"/{nb_parties} "
                            f"parties terminées"
                        )

        return resultats

    def afficher_resultats(
        self,
        resultats
    ):
        
    #    Affiche les résultats du tournoi de manière lisible
        
        print("\n")
        print("=" * 60)
        print("RÉSULTATS DU TOURNOI")
        print("=" * 60)

        for confrontation, stats in resultats.items():

            print(f"\n{confrontation}")

            print(
                f"Victoires J0 : "
                f"{stats['victoires_j0']}"
            )

            print(
                f"Victoires J1 : "
                f"{stats['victoires_j1']}"
            )

            print(
                f"Nuls : "
                f"{stats['nuls']}"
            )

            print(
                f"Total : "
                f"{stats['total']}"
            )


if __name__ == "__main__":
    """
    Point d'entrée principal du script
    Lance un tournoi avec 100 parties par confrontation
    """
    lanceur = LanceurParties()

    print("\nLancement du tournoi...\n")

    resultats = lanceur.lancer_tournoi(
        nb_parties=10
    )

    lanceur.afficher_resultats(
        resultats
    )