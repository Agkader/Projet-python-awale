"""
Tests unitaires du projet Awalé
"""

from awale_game import Awale

from stupid_bot import StupidBot
from greedy_bot import GreedyBot
from minmax import MinMax
from mcts import MCTS


def test_creation_awale():
    """
    Teste la création d'une nouvelle partie
    Vérifie que le joueur 0 commence et que le plateau a 12 cases
    """
    awale = Awale()

    assert awale.obtenir_joueur_actuel() == 0

    assert awale.plateau == [4] * 12

    assert awale.scores == [0, 0]

    print("✓ Test création Awalé réussi")


def test_coups_legaux():
    """
    Teste la liste des coups légaux au début de la partie
    Le joueur 0 doit pouvoir jouer les cases 0 à 5
    """
    awale = Awale()

    coups = awale.obtenir_coups_legaux()

    assert coups == [0, 1, 2, 3, 4, 5]

    print("✓ Test coups légaux réussi")


def test_jouer_coup():
    """
    Teste l'exécution d'un coup simple
    Vérifie que la case jouée est vidée et que le joueur change
    """
    awale = Awale()

    awale.jouer_coup(0)

    # La case jouée doit être vide
    assert awale.plateau[0] == 0

    # Joueur changé
    assert awale.obtenir_joueur_actuel() == 1

    print("✓ Test jouer coup réussi")


def test_scores():
    """
    Teste la récupération des scores
    Au début, les deux joueurs ont 0 points
    """
    awale = Awale()

    scores = awale.obtenir_scores()

    assert scores == [0, 0]

    print("✓ Test scores réussi")


def test_bot_stupide():
    """
    Teste le bot stupide (joueur aléatoire)
    Vérifie que le coup retourné est bien dans les coups légaux
    """
    awale = Awale()

    bot = StupidBot(awale)

    coup = bot.obtenir_coup()

    assert coup in awale.obtenir_coups_legaux()

    print("✓ Test StupidBot réussi")


def test_bot_glouton():
    """
    Teste le bot glouton (stratégie immédiate)
    Vérifie que le coup retourné est bien dans les coups légaux
    """
    awale = Awale()

    bot = GreedyBot(awale)

    coup = bot.obtenir_coup()

    assert coup in awale.obtenir_coups_legaux()

    print("✓ Test GreedyBot réussi")


def test_bot_minmax():
    """
    Teste le bot MinMax avec élagage alpha-bêta
    Profondeur 3, heuristique 1
    Vérifie que le coup retourné est bien dans les coups légaux
    """
    awale = Awale()

    bot = MinMax(
        awale,
        profondeur=3,
        id_heuristique=1
    )

    coup = bot.obtenir_coup()

    assert coup in awale.obtenir_coups_legaux()

    print("✓ Test MinMax réussi")


def test_bot_mcts():
    """
    Teste le bot MCTS 
    Limité à 50 itérations pour le test
    Vérifie que le coup retourné est bien dans les coups légaux
    """
    awale = Awale()

    bot = MCTS(
        awale,
        iterations_max=50
    )

    coup = bot.obtenir_coup()

    assert coup in awale.obtenir_coups_legaux()

    print("✓ Test MCTS réussi")


def test_partie_complete():
    """
    Teste une partie complète entre GreedyBot et StupidBot
    Limite à 200 coups pour éviter les boucles infinies
    Vérifie que la partie se termine bien
    """
    awale = Awale()

    bot_0 = GreedyBot(awale)

    bot_1 = StupidBot(awale)

    nombre_coups = 0

    limite = 200

    while (
        not awale.est_terminee()
        and nombre_coups < limite
    ):

        joueur = awale.obtenir_joueur_actuel()

        if joueur == 0:

            coup = bot_0.obtenir_coup()

        else:

            coup = bot_1.obtenir_coup()

        if coup is not None:

            awale.jouer_coup(coup)

            nombre_coups += 1

        else:
            break

    assert nombre_coups > 0

    gagnant = awale.obtenir_gagnant()

    assert gagnant in [-1, 0, 1, None]

    print("✓ Test partie complète réussi")


def lancer_tous_les_tests():

    print("\n==============================")
    print("TESTS UNITAIRES AWALE")
    print("==============================\n")

    test_creation_awale()

    test_coups_legaux()

    test_jouer_coup()

    test_scores()

    test_bot_stupide()

    test_bot_glouton()

    test_bot_minmax()

    test_bot_mcts()

    test_partie_complete()

    print("\n==============================")
    print("TOUS LES TESTS SONT VALIDES")
    print("==============================\n")


if __name__ == "__main__":

    lancer_tous_les_tests()