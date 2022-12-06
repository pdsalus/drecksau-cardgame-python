

from card.Stack import Stack


class Player:
  
  def __init__(self, username) -> None:
    self.name = username
    self.hand = Stack()
    self.pigs = Stack()


  def makeTurn(self, game) -> None:
    pass

  def canMakeTurn(self) -> bool:
    pass