__author__     = "Schliewe Lisa-Marie, Sigrist Loris, Salustowicz Piotr"
__copyright__  = "Copyright 2022, Rainbow"
__credits__    = {"Schliewe Lisa-Marie": ["Implementation"], "Sigrist Loris": ["Implementation"], "Piotr Salustowicz": ["Implementation"],}
__license__    = "NO"
__version__    = "1.2"
__maintainer__ = "Sigrist Loris"
__email__      = "sigrilo1@students.zhaw.ch"
__status__     = "Waiting for review"
__description__= "File containing the main game logic."


from card.Stack import Stack
from Player import Player
from Menu import printError, printWarning, clear_console, printNestedMsg


class Game:

  def __init__(self) -> None:
    self.running = False
    self.deck = {
      "MudCard": 21,
      "RainCard": 4,
      "BarnCard": 9,
      "LightningCard": 4,
      "LightningRodCard": 4,
      "FarmerCleansCard": 8,
      "FarmerIsMadCard": 4
    }


    
  # Setup

  def reset(self) -> None:
    """ Reset game objects to initial state.
    """
    self.setupPlayers()
    self.setupGameMode()
    self.setupBoardCards()

    self.running = True


  def setupBoardCards(self) -> None:
    """ Initial card distribution.
    """
    # Create card stacks
    self.new_cards = Stack(self)
    self.played_cards = Stack(self)

    # Fill card stacks
    for card_name, amount in self.deck.items():
      self.new_cards.addNewCard(card_name, amount)

    self.new_cards.shuffle()

    # Deal cards to players hands
    for i in range(len(self.players)*self.handCardAmount):
      self.players[i%len(self.players)].addToHand(self.new_cards.draw())


  def setupPlayers(self) -> None:
    """ Initialize players, their pigs and choose starting player.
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


  def setupGameMode(self) -> None:
    """Lets users select a game mode to play
    """
    self.game_mode = printNestedMsg([
      "Which game mode would you like to play?",
      ["Normal", "Quick", "With additional cards", "Quick + Additional cards"]
    ], True)

    # Change held card amount to 4 in case of quick play game mode
    if(self.game_mode in [1,3]):
      self.handCardAmount = 4
    else:
      self.handCardAmount = 3

    # Add additional card type to deck
    if(self.game_mode in [2,3]):
      self.deck["MudStormCard"] = 2


  def addPlayer(self) -> bool:
    """ Adds a player to the game.

    Returns:
        bool: True -> Player was added | False -> No Player added (Empty user input)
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
    """ Ask user which player should start.
    """
    self.current_player = printNestedMsg([
      "Who is the smallest pig? (Select the starting player)",
      [player.getName() for player in self.players]
    ], True)
    clear_console()


  def distributePigs(self) -> None:
    """ Distributes the correct amount of pigs to all players, depending on how many players there are.
    """
    for player in self.players:
      player.resetPigs(7-len(self.players))
  


  

  # Play

  def play(self) -> None:
    """ Plays out one game round for the current player, checks if they won and switches to next player.
    """
    self.printBoard()

    # Make sure only the current player sees their hand
    currPlayer = self.players[self.current_player]
    input("Make sure the current Player ["+currPlayer.getName()+"] has the device in front of them, then press enter to continue")
    
    # Execute turn for current player
    self.players[self.current_player].makeTurn()

    # Check if they won
    if self.hasWinner():
      self.printGameEndMessage()
    
    # Else switch current player to next
    else:
      self.current_player = self.current_player+1 if self.current_player+1<len(self.players) else 0


  def hasWinner(self):
    """ Checks if any of the players has won.
    Mainly necessary due to MudStorm 

    Returns:
        bool: True = Has a player that meets winning condition | False = Doesn't have a player that meets winning condition 
    """
    has_winner = False
    for player in self.players:
      if self.isWinner(player):
        has_winner = True
        break
    return has_winner


  def isWinner(self, player=None) -> bool:
    """ Checks if player has won the game.

    Args:
        player (Player, optional): Player to check winning condition for. Defaults to current player.

    Returns:
        bool: Whether player has won or not
    """
    # Set player to current player if none was passed
    player = player if player != None else self.players[self.current_player]

    # Check if all pigs of the player are dirty
    all_dirty = True
    for pig in player.getPigs().getCards():
      if not pig.isDirty():
        all_dirty = False
        break

    return all_dirty


  def printGameEndMessage(self):
    """Prints who has won and asks for an other go.
    """
    winner = []
    for player in self.players:
      if self.isWinner(player):
        winner.append(player)

    if len(winner) > 1:
      print("It's a draw between:")
      for player in winner:
        print(player.getName())
    else:
      print("\n\nCongrats", winner[0].getName(), "you won!🎉\n\n")

    again = printNestedMsg([
      "Would you like to play again?",
      ["No", "Yes"]
    ], True)

    if again == 1:
      self.reset()
    else:
      self.running = False


  def printBoard(self) -> None:
    """ Prints all pig cards and their attachments to the console.
    """
    clear_console()
    print("Board cards", "\n---")
    for i, player in enumerate(self.players):
      printNestedMsg([
        "\n"+str(i)+" "+player.getName(),
        player.getPigs().getInfo()
      ])
      


  def printRuleset(self) -> None:
    ruleset = '''
    Every player receives pig-cards and game cards.
    The aim of the game is to get all your pig-cards dirty.
    With every card you have 2 options: 
    Either play the card or discard it without using it (this will count as a turn). 
    Card explanation: 
    pig-cards: have two sides, a clean one and a dirty one.
    mud-cards: turn your clean pigs dirty
    rain-cards: all pigs that are not in barn will become clean again. 
    barn-cards: can be applied to your own pigs, to save them from rain.
    lightning-cards: burn away the barn of your opponents.
    lightning-rod-cards: protect your barn from lightning.
    farmer-cleans-cards: the farmer will clean one pig of your chosen opponent.
    farmer-is-mad-card: protects your pig in the barn from being cleaned by the farmer.
    mud-storm-card (only available when you play with additional cards):  all pigs without a barn have a 50 percent chance to get dirty.
    '''
    print(ruleset)
  

  def addPlayedCards(self, cards) -> None:
    """ Add a card to the played cards pile.

    Args:
        cards ([Card]): List of or single card
    """
    self.played_cards.add(cards)
  
  
  def drawNewCards(self, amount) -> list:
    """ Draws a given amount of cards from the new cards pile.
        If the desired amount of cards exceeds the amount of cards in this stack, 
        the played cards are reshuffled and reused as the new cards pile. 

    Args:
        amount (int): Number of cards to draw 

    Returns:
        [Card]: Drawn cards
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
    return self.running
    
    
  def getPlayers(self) -> list:
    return self.players

  
  def getNewCards(self) -> Stack:
    return self.new_cards

  
  def getPlayedCards(self) -> Stack:
    return self.played_cards
