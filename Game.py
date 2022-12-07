
from card.Stack import Stack
from Player import Player
from Menu import printError, printWarning
from card.MudCard import MudCard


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
    player_added = False
    while((player_added and len(self.players)<4) or len(self.players)<2): 
      player_added = self.addPlayer()
      if not player_added and len(self.players)<2:
        printWarning("There need to be at least 2 players to play")
      elif len(self.players)==4:
        print("maximum player count reached. Lets begin")

    self.setStartingPlayer()
    
    # Setup cards
    self.new_cards = Stack()
    self.played_cards = Stack()

    for card_name, amount in self.deck.items():
      self.addNewCard(card_name, amount)

    #self.running = True
    

  def addPlayer(self) -> bool:
    # Print player summary
    print("\nCurrently the following players are registered:")
    for player in self.players:
      print(player.getName())

    # Ask for additional player  
    print("\nTo add", "a" if len(self.players)==0 else "an other", "player just type their name and hit enter. \nIf everyone that likes to participate is registered just hit enter, without typing anything")
    player_name = str(input(":" )).strip()

    # Act on user input
    if len(player_name)>0:
      self.players.append(Player(player_name))
      return True
    else:
      return False
      

  def setStartingPlayer(self) -> None:
    #TODO Need hardening 
    for i, player in enumerate(self.players):
      print(str(i)+": ", player.getName())
    self.currentPlayer = int(input("Select the starting player by entering ther number:"))


  def addNewCard(self, type, amount=1) -> None:
    if type in globals():
      card_constructor = globals()[type]
      for i in range(amount):
        self.new_cards.add(card_constructor(self))
    
    else:
      print("Could not add card of type [", type, "] to new cards. Card type seems to be missing")
    
    self.new_cards.view()

  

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

  def getPlayers(self) -> list:
    return self.players
