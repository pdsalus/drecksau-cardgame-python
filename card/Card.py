
from __future__ import annotations
import card.Stack as stack_module 
import re


class Card:
  def __init__(self, game) -> None:
    self.type = None
    self.game = game
    self.children = stack_module.Stack(self.game)
  
 

  def printName(self) -> None:
    print(" ".join(re.split("(?=[A-Z])", self.type)).strip())
    #if(self.children)

  
  



