
from card.Card import Card


class PigCard(Card):

  def __init__(self, game) -> None:
    super().__init__(game)
    self.dirty = False


  def isDirty(self) -> bool:
    self.dirty

  def setDirty(self, dirty) -> None:
    self.dirty = dirty

  
