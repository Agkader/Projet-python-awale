"""
Classe StupidBot - Joueur aléatoire
"""
import random

class StupidBot:
    
   # Bot stupide qui joue un coup aléatoire parmi les coups légaux
    
    
    def __init__(self, awale):
        """
        Initialise le bot stupide
        :param
            awale: Instance du jeu Awalé
        """
        self.jeu = awale
    
    def obtenir_coup(self):
        
       # Retourne un coup aléatoire parmi les coups légaux
        
        coups_legaux = self.jeu.obtenir_coups_legaux()
        
        if not coups_legaux:
            return None
        
        return random.choice(coups_legaux)