
from __future__ import annotations
import card.Stack as stack_module 
import re


class Card:
  def __init__(self, game) -> None:
    self.type = None
    self.game = game
    self.children = stack_module.Stack(self.game)
  
 

  def printName(self, prefix="") -> None:
    print(prefix + self.getName())
   
  def print(self, prefix="") -> None:
    self.printName(prefix)
    for child in self.children.getCards():
      child.printName(" ")

  def getName(self) -> str:
    return " ".join(re.split("(?=[A-Z])", self.type)).strip()
  



