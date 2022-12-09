
from card.Card import Card


class PigCard(Card):

  def __init__(self, game) -> None:
    super().__init__(game)
    self.type = "PigCard"
    self.dirty = False


  def isDirty(self) -> bool:
    return self.dirty

  def setDirty(self, dirty) -> None:
    self.dirty = dirty

  def print(self) -> None:
    super().print("dirty " if self.dirty else "clean ")
