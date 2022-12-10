__author__     = "Schliewe Lisa-Marie, Sigrist Loris, Salustowicz Piotr"
__copyright__  = "Copyright 2022, Rainbow"
__credits__    = {"Schliewe Lisa-Marie": ["Implementation"], "Sigrist Loris": ["Implementation"], "Piotr Salustowicz": ["Implementation"],}
__license__    = "NO"
__version__    = "1.2"
__maintainer__ = "Schliewe Lisa-Marie"
__email__      = "schlilis@students.zhaw.ch"
__status__     = "Waiting for review"

from card.Stack import Stack
from Player import Player
from Menu import printError, printWarning, clear_console, printNestedMsg

class Game:

  def __init__(self) -> None:
    self.running = False
    self.handCardAmount = 3
    self.deck = {
      "MudCard": 21,
      "RainCard": 4,
      "BarnCard": 9,    #Von BardCard zu BarnCard gewechseld
      "LightningCard": 4,
      "LightningRodCard": 4,
      "FarmerCleansCard": 8,
      "FarmerIsMadCard": 4
    }


    
  # Setup

  def reset(self) -> None:
    """
    ???
    """    
    self.setupPlayers()
    self.setupBoardCards()

    self.running = True


  def setupBoardCards(self) -> None:
    """
    ???
    """ 
    self.new_cards = Stack(self)
    self.played_cards = Stack(self)

    for card_name, amount in self.deck.items():
      self.new_cards.addNewCard(card_name, amount)

    self.new_cards.shuffle()

    for i in range(len(self.players)*self.handCardAmount):
      self.players[i%len(self.players)].addToHand(self.new_cards.draw())


  def setupPlayers(self) -> None:
    """
    ???
    """ 
    # Player registration
    self.players = []
    players_ready = False
    while(not players_ready): 
      players_ready = not self.addPlayer()
      if players_ready and len(self.players)<2:
        printWarning("There need to be at least 2 players to play")
        players_ready = False
      elif len(self.players)==4:
        print("maximum player count reached. Lets begin")
        players_ready = True
    
    self.setStartingPlayer()
    self.distributePigs()


  def addPlayer(self) -> bool:
    """
    ???
    """ 
    # Print player summary
    print("\nCurrently the following players are registered:")
    for player in self.players:
      print(player.getName())

    # Ask for additional player  
    print("\nTo add", "a" if len(self.players)==0 else "an other", "player just type their name and hit enter. \nIf everyone that likes to participate is registered just hit enter, without typing anything")
    player_name = str(input(":" )).strip()
    clear_console()

    # Act on user input
    if len(player_name)>0:
      self.players.append(Player(self, player_name))
      return True
    else:
      return False

     
  def setStartingPlayer(self) -> None:
    """
    ???
    """
    self.current_player = printNestedMsg([
      "Select the starting player",
      [player.getName() for player in self.players]
    ], True)
    clear_console()


  def distributePigs(self) -> None:
    """
    ???
    """
    for player in self.players:
      player.resetPigs(7-len(self.players))
  


  

  # Play

  def play(self) -> None:
    """
    ???
    """
    currPlayer = self.players[self.current_player]
    input("Make sure the current Player ["+currPlayer.getName()+"] has the device in front of them, then press ender to continue")
    
    self.printBoard()

    self.players[self.current_player].makeTurn()

    if self.hasWinner():
      #TODO Replay functionality
      self.running = False
    
    else:
      self.current_player = self.current_player+1 if self.current_player+1<len(self.players) else 0


  def hasWinner(self, player=None) -> bool:
    """
    ???
    """
    player = player if player != None else self.players[self.current_player]

    all_dirty = True
    for pig in player.getPigs().getCards():
      if not pig.isDirty():
        all_dirty = False
        break

    return all_dirty


  def printBoard(self) -> None:
    """
    ???
    """
    clear_console()
    print("Board cards", "\n---")
    for i, player in enumerate(self.players):
      print()
      print(i, player.getName())
      player.printPigs()    


  def printRuleset(self) -> None:
    """
    ???
    """
    pass
  

  def addPlayedCards(self, cards) -> None:
    """
    ???
    """
    self.played_cards.add(cards)
  
  
  def drawNewCards(self, amount) -> list:
    """
    ???
    """
    # If there are enough cards in the stack, just return the desired amount of cards
    if self.new_cards.length() > amount:
      return self.new_cards.draw(amount)
    
    # Get all remaining cards
    drawn = self.new_cards.draw(self.new_cards.length())

    # Make played cards to new cards
    self.played_cards.shuffle()
    self.new_cards.setCards(self.played_cards.getCards())
    self.played_cards.setCards([])

    if len(drawn) < amount:
      drawn + self.new_cards.draw(amount-len(drawn))
    
    return drawn


  # Getter/Setter
  def isRunning(self) -> bool:
    """
    ???
    """
    return self.running
    
  def getPlayers(self) -> list:
    """
    ???
    """
    return self.players

  def getNewCards(self) -> Stack:
    """
    ???
    """
    return self.new_cards

  def getPlayedCards(self) -> Stack:
    """
    ???
    """
    return self.played_cards
