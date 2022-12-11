from card.ActionCard import ActionCard
from card.PigCard import PigCard
from card.BarnCard import BarnCard
from card.FarmerIsMadCard import FarmerIsMadCard

class FarmerIsMadCard(ActionCard):
  
  def __init__(self, game) -> None:
    super().__init__(game)
    self.type = "FarmerIsMadCard"

  def action(self, target):
    return target.getChildren()

  def condition(self, target) -> bool:
    if(type(target) == PigCard and target.hasChildOfType(BarnCard) and not target.hasChildOfType(FarmerIsMadCard)):
      return True
    return False


