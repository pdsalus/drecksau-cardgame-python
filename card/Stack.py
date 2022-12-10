__author__     = "Schliewe Lisa-Marie, Sigrist Loris, Salustowicz Piotr"
__copyright__  = "Copyright 2022, Rainbow"
__credits__    = {"Schliewe Lisa-Marie": ["Implementation"], "Sigrist Loris": ["Implementation"], "Piotr Salustowicz": ["Implementation"],}
__license__    = "NO"
__version__    = "1.2"
__maintainer__ = "Schliewe Lisa-Marie"
__email__      = "schlilis@students.zhaw.ch"
__status__     = "Waiting for review"

import random
from Menu import printWarning
from card.PigCard import PigCard
from card.MudCard import MudCard
from card.BarnCard import BarnCard


class Stack:
  
  def __init__(self, game) -> None:
    """
    ???
    """
    self.cards = []
    self.game = game

  
  def shuffle(self, eagerness=2) -> None:
    """
    ???
    """
    for turn in range(eagerness):
      for i in range(len(self.cards)):
        random_index = random.randrange(0,len(self.cards)-1)
        self.cards.insert(random_index, self.cards[i])
        self.cards.pop(i if i<random_index else min(len(self.cards)-1, i+1))

  def draw(self, amount=1) -> list:
    """
    ???
    """
    drawn = self.cards[0:amount]
    self.cards = self.cards[amount:]
    return drawn

  def drawOne(self, pos):
    """
    ???
    """
    drawn = self.cards[pos]
    self.cards = self.cards[:pos] + self.cards[min(len(self.cards), pos+1):] 
    return drawn

  def view(self) -> None:
    """
    ???
    """
    for card in self.cards:
      card.print()


  def add(self, card, position="end") -> None:
    """
    ???
    """
    if(type(card) != list):
      card = [card]
    for card_item in card:
      if position == "start":
        self.cards.insert(0, card_item)
      else:
        self.cards.append(card_item)

  def clear(self) -> None:
    """
    ???
    """
    self.cards.clear()

  def addNewCard(self, type, amount=1) -> None:
    """
    ???
    """
    if type in globals():
      card_constructor = globals()[type]
      for i in range(amount):
        self.add(card_constructor(self.game))
    
    else:
      printWarning("Could not add card of type ["+ type +"] to new cards. Card type seems to be missing")
    
    
  def length(self) -> int:
    """
    ???
    """
    return len(self.cards)

  # Getter/Setter
    
  def getCards(self) -> list:
    """
    ???
    """
    return self.cards
  
  def setCards(self, cards) -> None:
    """
    ???
    """
    self.cards = cards
    
