from Game import Game
import Stack
from abc import ABC, abstractmethod

class Card(ABC):
  def __init__(self, game) -> None:
    self.type = None
    self.game = game
    self.children = Stack()
  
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

  def determineTarget(self):
    pass



