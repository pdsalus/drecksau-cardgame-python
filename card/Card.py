__author__     = "Schliewe Lisa-Marie, Sigrist Loris, Salustowicz Piotr"
__copyright__  = "Copyright 2022, Rainbow"
__credits__    = {"Schliewe Lisa-Marie": ["Implementation"], "Sigrist Loris": ["Implementation"], "Piotr Salustowicz": ["Implementation"],}
__license__    = "NO"
__version__    = "1.2"
__maintainer__ = "Sigrist Loris"
__email__      = "sigrilo1@students.zhaw.ch"
__status__     = "Waiting for review"
__description__= "File containing the class 'card'. On top of this class all the other cards are build on."


import card.Stack as stack_module 
import re


class Card:
  def __init__(self, game) -> None:
    self.type = None
    self.game = game
    self.children = stack_module.Stack(self.game)
  


  def printName(self, prefix="") -> None:
    """ Prints card name to the console.

    Args:
        prefix (str, optional): String to prefix name with. Defaults to "".
    """
    print(prefix + self.getName())
   

  def print(self, prefix="") -> None:
    """ Print card name and it's attachments to the console.

    Args:
        prefix (str, optional):String to prefix name with. Defaults to "".
    """
    self.printName(prefix)
    for child in self.children.getCards():
      child.printName(" ")


  def getName(self) -> str:
    """ Splits type and returns it as card name.
    """
    return " ".join(re.split("(?=[A-Z])", self.type)).strip()


  def getInfo(self, namePrefix="") -> list:
    info = []
    info.append(namePrefix + self.getName())
    info.append(self.children.getInfo())
    return info


  def hasChildOfType(self, cardType) -> bool:
    """ Check if any attachment has the passed type.

    Args:
        type (Type): Type definition to check against

    Returns:
        bool: Whether card has child card of type 
    """
    has_child = False

    for child in self.children.getCards():
      if(type(child) == cardType):
        has_child = True
        break
    
    return has_child



  # Getter/Setter

  def getChildren(self):
    """ Funktion to return the 'children' (subcards) of a card.

    Returns:
        All the 'children' (subcards) of the current card.
    """
    return self.children

  
  



