

from card.Stack import Stack


class Player:
  
  def __init__(self, game, username) -> None:
    self.game = game
    self.name = str(username)
    self.hand = Stack(self.game)
    self.pigs = Stack(self.game)


  def makeTurn(self, game) -> None:
    pass

  def canMakeTurn(self) -> bool:
    pass

  def printPigs(self) -> None:
    self.pigs.view()

  def getName(self) -> str:
    return self.name

  def getPigs(self) -> list:
    return self.pigs