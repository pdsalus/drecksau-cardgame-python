__author__     = "Schliewe Lisa-Marie, Sigrist Loris, Salustowicz Piotr"
__copyright__  = "Copyright 2022, Rainbow"
__credits__    = {"Schliewe Lisa-Marie": ["Implementation"], "Sigrist Loris": ["Implementation"], "Piotr Salustowicz": ["Implementation"],}
__license__    = "NO"
__version__    = "1.2"
__maintainer__ = "Schliewe Lisa-Marie"
__email__      = "schlilis@students.zhaw.ch"
__status__     = "Waiting for review"

#from __future__ import annotations #Prof sagt, dass wir unser program ohne dieses Modul machen müssen.
import card.Stack as stack_module 
import re


class Card:
  def __init__(self, game) -> None:
    """
    ???
    """
    self.type = None
    self.game = game
    self.children = stack_module.Stack(self.game)
  
 

  def printName(self, prefix="") -> None:
    """
    ???
    """
    print(prefix + self.getName())
   
  def print(self, prefix="") -> None:
    """
    ???
    """
    self.printName(prefix)
    for child in self.children.getCards():
      child.printName(" ")

  def getName(self) -> str:
    """
    ???
    """
    return " ".join(re.split("(?=[A-Z])", self.type)).strip()

  def getChildren(self):
    return self.children

  def hasChildOfType(self, type):
    has_child = False

    for child in self.children.getCards():
      if(type(child) == type):
        has_child = True
        break
    
    return has_child
  



