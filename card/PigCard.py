__author__     = "Schliewe Lisa-Marie, Sigrist Loris, Salustowicz Piotr"
__copyright__  = "Copyright 2022, Rainbow"
__credits__    = {"Schliewe Lisa-Marie": ["Implementation"], "Sigrist Loris": ["Implementation"], "Piotr Salustowicz": ["Implementation"],}
__license__    = "NO"
__version__    = "1.2"
__maintainer__ = "Sigrist Loris"
__email__      = "sigrilo1@students.zhaw.ch"
__status__     = "Waiting for review"
__description__= "This file contains the 'PigCard' class. This class is build on top of the 'Card' class."


from card.Card import Card


class PigCard(Card):

  def __init__(self, game) -> None:
    super().__init__(game)
    self.type = "PigCard"
    self.dirty = False


  def print(self) -> None:
    """ Prints the dirty status indication, next to the pig.
    """
    super().print("dirty " if self.dirty else "clean ")

  def getInfo(self, namePrefix="") -> list:
    return super().getInfo(namePrefix + ("dirty " if self.dirty else "clean "))

  # Getter/Setter
  def isDirty(self) -> bool:
    """ Check dirt-status of pig.

    Returns:
        bool: True = pig is dirty | False = pig is clean
    """
    return self.dirty

  
  def setDirty(self, dirty) -> None:
    """ Sets the status of the pig to dirty or clean. (Boolean)
    """
    self.dirty = dirty

