
from card.Stack import Stack
from Player import Player
from Menu import printError, printWarning, clear_console

class Game:

  def __init__(self) -> None:
    self.running = False
    self.handCardAmount = 3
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
    self.setupPlayers()
    self.setupBoardCards()

    #self.running = True
    self.new_cards.view()
    self.printBoard()

  def setupBoardCards(self) -> None
    self.new_cards = Stack(self)
    self.played_cards = Stack(self)

    for card_name, amount in self.deck.items():
      self.new_cards.addNewCard(card_name, amount)

    self.new_cards.shuffle()

    for i in range(len(self.players)*self.handCardAmount):
      self.players[i%len(self.players)].addToHand(self.new_cards.draw())

  def setupPlayers(self) -> None:
    # Player registration
    self.players = []
    players_ready = False
    while(not players_ready): 
      players_ready = not self.addPlayer()
      clear_console()
      if players_ready and len(self.players)<2:
        printWarning("There need to be at least 2 players to play")
        players_ready = False
      elif len(self.players)==4:
        print("maximum player count reached. Lets begin")
        players_ready = True
    
    self.setStartingPlayer()
    self.distributePigs()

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
      self.players.append(Player(self, player_name))
      return True
    else:
      return False
      
  def setStartingPlayer(self) -> None:
    #TODO Need hardening 
    clear_console()
    for i, player in enumerate(self.players):
      print(str(i)+": ", player.getName())
    self.currentPlayer = int(input("Select the starting player by entering ther number:"))

  def distributePigs(self) -> None:
    for player in self.players:
      player.resetPigs(7-len(self.players))
  


  

  # Play

  def play(self) -> None:
    pass

  def hasWinner(self) -> bool:
    return True

  def printBoard(self) -> None:
    for i, player in enumerate(self.players):
      print(i, player.getName())
      player.printPigs()

      

  def printRuleset(self) -> None:
    pass
  


  # Getter/Setter
  def isRunning(self) -> bool:
    return self.running
    
  def getPlayers(self) -> list:
    return self.players
