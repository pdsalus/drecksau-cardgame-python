


class Stack:
  
  def __init__(self) -> None:
    self.cards = []

  
  def shuffle(self) -> None:
    pass

  def draw(self, amount=1) -> list:
    pass

  def view(self) -> None:
    for card in self.cards:
      card.printName()


  def add(self, card, position="end") -> None:
    if position == "start":
      self.cards.insert(0, card)
    else:
      self.cards.append(card)