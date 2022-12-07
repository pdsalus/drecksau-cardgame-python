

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

  def addToHand(self, cards):
    if type(cards) is not list:
      cards = [cards]

    for card in cards:
      self.hand.add(card)


  def getName(self) -> str:
    return self.name

  def getPigs(self) -> list:
    return self.pigs
  
  def setPigs(self, pigs) -> None:
    self.pigs = pigs

  def resetPigs(self, amount):
    self.pigs.clear()
    self.pigs.addNewCard("PigCard", amount)