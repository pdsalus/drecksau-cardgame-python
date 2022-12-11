from card.ActionCard import ActionCard
from card.BarnCard import BarnCard


"""
Additional Card to game
All Pigs in the open have a random (50/50) Chance to get dirty. Thys Card can be played at any Point, just like the RainCard. (Only 2 Cards in Deck)
"""

class MudStormCard(ActionCard):

  def __init__(self, game) -> None:
    super().__init__(game)
    self.type = "MudStormCard"

  def action(self, target):
    """ Description in the ActionCard class
    """
    all_players = self.game.getPlayers()
    for player_index in all_players:
      all_pigs = player_index.getPigs().getCards()
      for one_pig in all_pigs:
        if not one_pig.hasChildOfType(BarnCard):
          if random.randint(0, 1)==1:
            one_pig.setDirty(True)
    return self.game.getPlayedCards()

  def condition(self, target) -> bool:
    """ Description in the ActionCard class
    """
    return True

  def determineTarget(self, player):
    """ Overrides the determineTarget funktion in the ActionCard class to target all pigs
    """
    return None
