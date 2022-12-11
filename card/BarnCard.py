from card.ActionCard import ActionCard
from card.PigCard import PigCard

class BarnCard(ActionCard):
  
  def __init__(self, game) -> None:
    super().__init__(game)
    self.type = "BarnCard"

  def action(self, target):
    """ Description in the ActionCard class
    """
    return target.getChildren()

  def condition(self, target) -> bool:
    """ Description in the ActionCard class
    """
    if(type(target) == PigCard and not target.hasChildOfType(BarnCard)):
      return True
    return False


