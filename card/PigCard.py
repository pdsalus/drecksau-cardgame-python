__author__     = "Schliewe Lisa-Marie, Sigrist Loris, Salustowicz Piotr"
__copyright__  = "Copyright 2022, Rainbow"
__credits__    = {"Schliewe Lisa-Marie": ["Implementation"], "Sigrist Loris": ["Implementation"], "Piotr Salustowicz": ["Implementation"],}
__license__    = "NO"
__version__    = "1.2"
__maintainer__ = "Sigrist Loris"
__email__      = "sigrilo1@students.zhaw.ch"
__status__     = "Waiting for review"
__description__= "This file contains the 'LightningCard' class. This class is build on top of the 'Card' class."

from card.Card import Card


class PigCard(Card):

  def __init__(self, game) -> None:
    super().__init__(game)
    self.type = "PigCard"
    self.dirty = False


  def print(self) -> None:
    super().print("dirty " if self.dirty else "clean ")



  # Getter/Setter
  def isDirty(self) -> bool:
    return self.dirty

  def setDirty(self, dirty) -> None:
    self.dirty = dirty

