from card.ActionCard import ActionCard
from card.PigCard import PigCard
from card.BarnCard import BarnCard

class FarmerIsMadCard(ActionCard):
  
  def __init__(self, game) -> None:
    super().__init__(game)
    self.type = "FarmerIsMadCard"

  def action(self, target):
    """ Description in the ActionCard class
    """
    return target.getChildren()

  def condition(self, target) -> bool:
    """ Description in the ActionCard class
    """
    if(type(target) == PigCard and target.hasChildOfType(BarnCard) and not target.hasChildOfType(FarmerIsMadCard)):
      return True
    return False


