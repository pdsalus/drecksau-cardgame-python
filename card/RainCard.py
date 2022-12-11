from card.ActionCard import ActionCard
from card.BarnCard import BarnCard

class RainCard(ActionCard):
  
  def __init__(self, game) -> None:
    super().__init__(game)
    self.type = "RainCard"

  def action(self, target):
    """ Description in the ActionCard class
    """
    all_players = self.game.getPlayers()
    for player_index in all_players:
      all_pigs = player_index.getPigs().getCards()
      for one_pig in all_pigs:
        if not one_pig.hasChildOfType(BarnCard):
          one_pig.setDirty(False)
    return self.game.getPlayedCards()

  def condition(self, target) -> bool:
    """ Description in the ActionCard class
    """
    return True

  def determineTarget(self, player):
    """ Overrides the determineTarget funktion in the ActionCard class to target all pigs
    """
    return None

