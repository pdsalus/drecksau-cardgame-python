from card.Card import Card
from abc import abstractmethod

class ActionCard(Card):

  def execute(self) -> bool:

    target = self.determineTarget()
    condition_check = self.condition(target)
    if(len(condition_check) == 0):
      self.action(target)
      return True
    else:
      print(condition_check)
      return False
  

  @abstractmethod
  def action(self, target) -> None:
    pass
  
  
  @abstractmethod
  def condition(self, target) -> str:
    pass