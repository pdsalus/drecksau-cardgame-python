from card.ActionCard import ActionCard
from card.BarnCard import BarnCard

class RainCard(ActionCard):
  
  def __init__(self, game) -> None:
    super().__init__(game)
    self.type = "RainCard"

  def action(self, target):
    all_players = self.game.getPlayers()
    for player_index in all_players:
      all_pigs = player_index.getPigs().getCards()
      for one_pig in all_pigs:
        if not one_pig.hasChildOfType(BarnCard):
          one_pig.setDirty(False)
    return self.game.getPlayedCards()

  def condition(self, target) -> bool:
    return True

  def determineTarget(self, player):
    return None

