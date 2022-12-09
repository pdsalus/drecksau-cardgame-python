from card.ActionCard import ActionCard
from Menu import printWarning

class MudCard(ActionCard):

  def __init__(self, game) -> None:
    super().__init__(game)
    self.type = "MudCard"

  def action(self, target) -> None:
    target.setDirty(True)
    return self.game.getPlayedCards()

  def condition(self, target) -> bool:
    if(target != None):
      if(target.type == "PigCard" and not target.isDirty()):
        return True
      else:
        printWarning("Mud Card can only be applied to clean pigs")
    return False
    
  #def determineTarget(self):


