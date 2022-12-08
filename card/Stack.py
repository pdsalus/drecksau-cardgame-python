
from card.MudCard import MudCard
from card.PigCard import PigCard

class Stack:
  
  def __init__(self, game) -> None:
    self.cards = []
    self.game = game

  
  def shuffle(self) -> None:
    pass

  def draw(self, amount=1) -> list:
    pass

  def view(self) -> None:
    for card in self.cards:
      card.print()


  def add(self, card, position="end") -> None:
    if position == "start":
      self.cards.insert(0, card)
    else:
      self.cards.append(card)

  def clear(self) -> None:
    self.cards.clear()

  def addNewCard(self, type, amount=1) -> None:
    if type in globals():
      card_constructor = globals()[type]
      for i in range(amount):
        self.add(card_constructor(self.game))
    
    else:
      print("Could not add card of type [", type, "] to new cards. Card type seems to be missing")
    
    
  # Getter/Setter
    
  def getCards(self) -> list:
    return self.cards
    