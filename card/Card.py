
from __future__ import annotations
import card.Stack as stack_module 
import re


class Card:
  def __init__(self, game) -> None:
    self.type = None
    self.game = game
    self.children = stack_module.Stack(self.game)
  
 

  def printName(self, prefix="") -> None:
    print(prefix + " ".join(re.split("(?=[A-Z])", self.type)).strip())
   
  def print(self) -> None:
    self.printName()
    for child in self.children.getCards():
      child.printName(" ")

  
  



