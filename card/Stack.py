__author__     = "Schliewe Lisa-Marie, Sigrist Loris, Salustowicz Piotr"
__copyright__  = "Copyright 2022, Rainbow"
__credits__    = {"Schliewe Lisa-Marie": ["Implementation"], "Sigrist Loris": ["Implementation"], "Piotr Salustowicz": ["Implementation"],}
__license__    = "NO"
__version__    = "1.2"
__maintainer__ = "Sigrist Loris"
__email__      = "sigrilo1@students.zhaw.ch"
__status__     = "Waiting for review"
__description__= "This file contains the 'Stack' class. All drawn and discarded cards end up in a stack."


import random
from Menu import printWarning
from card.PigCard import PigCard
from card.MudCard import MudCard
from card.MudStormCard import MudStormCard
from card.BarnCard import BarnCard
from card.RainCard import RainCard
from card.LightningCard import LightningCard
from card.LightningRodCard import LightningRodCard
from card.FarmerCleansCard import FarmerCleansCard
from card.FarmerIsMadCard import FarmerIsMadCard


class Stack:
  
  def __init__(self, game) -> None:
    self.cards = []
    self.game = game

  
  def shuffle(self, eagerness=2) -> None:
    """ Reshuffle this stacks cards a given amount of times.

    Args:
        eagerness (int, optional): Amount of times the shuffle logic should be executed. Defaults to 2.
    """
    for turn in range(eagerness):
      for i in range(len(self.cards)):
        random_index = random.randrange(0,len(self.cards)-1)
        self.cards.insert(random_index, self.cards[i])
        self.cards.pop(i if i<random_index else min(len(self.cards)-1, i+1))


  def draw(self, amount=1) -> list:
    """ Draw a given amount of cards from top of the stack.

    Args:
        amount (int, optional): Number of cards. Defaults to 1.

    Returns:
        [Card]: Drawn cards
    """
    drawn = self.cards[0:amount]
    self.cards = self.cards[amount:]
    return drawn


  def drawOne(self, pos):
    """ Draw one card from a given position in the stack.

    Args:
        pos (int): Position in stack

    Returns:
        Card: _description_
    """
    drawn = self.cards[pos]
    self.cards = self.cards[:pos] + self.cards[min(len(self.cards), pos+1):] 
    return drawn


  def drawOneOfType(self, cardType):
    """Returns first card, which is instance of passed type.

    Args:
        type (Type): Class type to check against

    Returns:
        [Card]: Desired card in a list or empty list
    """
    first_of_type = None
    for i, card in enumerate(self.cards):
      if(type(card) == cardType):
        first_of_type = i
        break

    return [self.drawOne(first_of_type)] if first_of_type != None else []

  

  def view(self) -> None:
    """ Print all cards and their attachments.
    """
    for card in self.cards:
      card.print()


  def add(self, card, position="end") -> None:
    """ Adds a card, depending on the given position, to the beginning or end of a stack.

    Args:
        card (Card): Card which should be added to the stack
        position (str, optional): Position("start"|"end") to add the card at. Defaults to "end".
    """
    if(type(card) != list):
      card = [card]
    for card_item in card:
      if position == "start":
        self.cards.insert(0, card_item)
      else:
        self.cards.append(card_item)


  def clear(self) -> None:
    """Removes all cards from the stack.
    """
    self.cards.clear()


  def addNewCard(self, type, amount=1) -> None:
    """ Initializes a given amount of cards of the type, and adds them to the stack.

    Args:
        type (str): Card type name
        amount (int, optional): Number of cards to create. Defaults to 1.
    """
    if type in globals():
      card_constructor = globals()[type]
      for i in range(amount):
        self.add(card_constructor(self.game))
    
    else:
      printWarning("Could not add card of type ["+ type +"] to new cards. Card type seems to be missing")
    
    
  def length(self) -> int:
    """ Amount of cards in the stack.

    Returns:
        int: Amount of cards
    """
    return len(self.cards)

  def getInfo(self) -> list:
    return [card.getInfo() for card in self.cards]

  # Getter/Setter
    
  def getCards(self) -> list:
    return self.cards
  
  
  def setCards(self, cards) -> None:
    self.cards = cards
    
