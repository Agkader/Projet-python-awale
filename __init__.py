"""
Package Awalé - Jeu Awalé avec plusieurs stratégies IA
"""

__version__ = "1.0"
__author__ = "Groupe d'étudiants"

from awale_game import Awale
from human import Human
from stupid_bot import StupidBot
from greedy_bot import GreedyBot
from minmax import MinMax
from mcts import MCTS
from sommet import Sommet

__all__ = [
    'Awale',
    'Human',
    'StupidBot',
    'GreedyBot',
    'MinMax',
    'MCTS',
    'Sommet',
]
