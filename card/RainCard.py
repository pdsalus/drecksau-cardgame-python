__author__     = "Schliewe Lisa-Marie, Sigrist Loris, Salustowicz Piotr"
__copyright__  = "Copyright 2022, Rainbow"
__credits__    = {"Schliewe Lisa-Marie": ["Implementation"], "Sigrist Loris": ["Implementation"], "Piotr Salustowicz": ["Implementation"],}
__license__    = "NO"
__version__    = "1.2"
__maintainer__ = "Piotr Salustowicz"
__email__      = "saluspio@students.zhaw.ch"
__status__     = "Waiting for review"
__description__= "This file contains the 'RainCard' class. This class is build on top of the 'ActionCard' class."


from card.ActionCard import ActionCard
from card.BarnCard import BarnCard


class RainCard(ActionCard):
  
  def __init__(self, game) -> None:
    super().__init__(game)
    self.type = "RainCard"

    
  def action(self, target):
    #Select all players
    all_players = self.game.getPlayers()
    #Iterate through all the players
    for player_index in all_players:
      #Select all pig of the player
      all_pigs = player_index.getPigs().getCards()
      #Iterate through all the pigs
      for one_pig in all_pigs:
        #Check if the pigs are in a barn
        if not one_pig.hasChildOfType(BarnCard):
          one_pig.setDirty(False)
    return self.game.getPlayedCards()

  
  def condition(self, target, print_error=True) -> bool:
    return True

  
  def determineTarget(self, player):
    """ Overrides the determineTarget funktion in the 'ActionCard' class to target all pigs.
    """
    return None

