__author__     = "Schliewe Lisa-Marie, Sigrist Loris, Salustowicz Piotr"
__copyright__  = "Copyright 2022, Rainbow"
__credits__    = {"Schliewe Lisa-Marie": ["Implementation"], "Sigrist Loris": ["Implementation"], "Piotr Salustowicz": ["Implementation"],}
__license__    = "NO"
__version__    = "1.2"
__maintainer__ = "Schliewe Lisa-Marie"
__email__      = "schlilis@students.zhaw.ch"
__status__     = "Waiting for review"

from card.Stack import Stack
from Menu import printNestedMsg


class Player:
  
  def __init__(self, game, username) -> None:
    """
    ???
    """
    self.game = game
    self.name = str(username)
    self.hand = Stack(self.game)
    self.pigs = Stack(self.game)


  def makeTurn(self) -> None:
    """
    ???
    """
    if(self.canMakeTurn):
      selected_card_index = None
      selected_card = None
      can_use_card = False
      while(not can_use_card):
        # Select card to play
        selected_card_index = printNestedMsg(
          ["\nHand cards \n---", 
          [card.getName() for card in self.hand.getCards()]],
          is_select=True
        )
        selected_card = self.hand.getCards()[selected_card_index]

        # Select target to apply card to
        effect_target = selected_card.determineTarget(self)
        if(selected_card.condition(effect_target)):
          can_use_card = True
      
      # Apply card effect
      end_target = selected_card.action(effect_target)

      # Add played card to target stack
      end_target.add(self.hand.drawOne(selected_card_index))
      # Draw new card 
      self.hand.add(self.game.getNewCards().draw())
    
    else:
      hand_amount = self.hand.length()
      self.game.getPlayedCards().add(self.hand.draw(hand_amount))
      self.hand.add(self.game.getNewCards().draw(hand_amount))



  def canMakeTurn(self) -> bool:
    """
    ???
    """
    return True

  def printPigs(self) -> None:
    """
    ???
    """
    self.pigs.view()

  def addToHand(self, cards):
    """
    ???
    """
    if type(cards) is not list:
      cards = [cards]

    for card in cards:
      self.hand.add(card)


  def getName(self) -> str:
    """
    ???
    """
    return self.name

  def getPigs(self) -> list:
    """
    ???
    """
    return self.pigs
  
  def setPigs(self, pigs) -> None:
    """
    ???
    """
    self.pigs = pigs

  def resetPigs(self, amount):
    """
    ???
    """
    self.pigs.clear()
    self.pigs.addNewCard("PigCard", amount)
