

from card.Stack import Stack
from Menu import printNestedMsg


class Player:
  
  def __init__(self, game, username) -> None:
    self.game = game
    self.name = str(username)
    self.hand = Stack(self.game)
    self.pigs = Stack(self.game)


  def makeTurn(self) -> None:
    if(self.canMakeTurn):
      selected_card = printNestedMsg(
        ["\nHand cards \n---", 
        [card.getName() for card in self.hand.getCards()]],
        is_select=True
      )
      
      target = self.hand.getCards()[selected_card].execute(self)
      # Add played card to target stack
      target.add(self.hand.drawOne(selected_card))
      # Draw new card 
      self.hand.add(self.game.getNewCards().draw())
    
    else:
      hand_amount = self.hand.length()
      self.game.getPlayedCards().add(self.hand.draw(hand_amount))
      self.hand.add(self.game.getNewCards().draw(hand_amount))



  def canMakeTurn(self) -> bool:
    return True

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