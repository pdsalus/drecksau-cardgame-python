from card.Stack import Stack


class Game:
  def __init__(self) -> None:
    self.running = False
    self.deck = {
      "MudCard": 21,
      "RainCard": 4,
      "BardCard": 9,
      "LightningCard": 4,
      "LightningRodCard": 4,
      "FarmerCleansCard": 8,
      "FarmerIsMadCard": 4
    }


    
  # Setup

  def reset(self) -> None:
    
    # Setup players
    self.players = []
    while(self.addPlayer()): pass

    self.new_cards = Stack()
    self.played_cards = Stack()
    self.currentPlayer = 0
    pass

  def addPlayer(self) -> bool:
    pass

  def setStartingPlayer(self) -> None:
    pass

  def addNewCard(type, amount=1) -> None:
    pass

  

  # Play

  def play(self) -> None:
    pass

  def hasWinner(self) -> bool:
    pass

  def printBoard(self) -> None:
    pass

  def printRuleset(self) -> None:
    pass
  
  # Getter/Setter
  def isRunning(self) -> bool:
    return self.running
