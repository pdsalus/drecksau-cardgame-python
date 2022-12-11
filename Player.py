__author__     = "Schliewe Lisa-Marie, Sigrist Loris, Salustowicz Piotr"
__copyright__  = "Copyright 2022, Rainbow"
__credits__    = {"Schliewe Lisa-Marie": ["Implementation"], "Sigrist Loris": ["Implementation"], "Piotr Salustowicz": ["Implementation"],}
__license__    = "NO"
__version__    = "1.2"
__maintainer__ = "Schliewe Lisa-Marie"
__email__      = "schlilis@students.zhaw.ch"
__status__     = "Waiting for review"
__description__= "Main file containing the Player class and it's functions."


from card.Stack import Stack
from Menu import printNestedMsg, printWarning


class Player:
  
  def __init__(self, game, username) -> None:
    self.game = game
    self.name = str(username)
    self.hand = Stack(self.game)
    self.pigs = Stack(self.game)


  def makeTurn(self) -> None:
    """ Execute a turn as the player
    """
    if(self.canMakeTurn()):
      selected_card_index = None
      selected_card = None
      exec_selected = True
      can_use_card = False
      while(not can_use_card):
        # Select card to play
        selected_card_index = printNestedMsg(
          ["\nHand cards \n---", 
          [card.getName() for card in self.hand.getCards()]+["PRINT RULESET"]],
          is_select=True
        )

        # Check if player wants to print the ruleset
        if(selected_card_index == self.hand.length()):
          self.game.printRuleset()
          continue

        # Check if card should be executed
        exec_selected = self.shouldExecSelected()
        
        if(exec_selected):
          selected_card = self.hand.getCards()[selected_card_index]

          # Select target to apply card to
          effect_target = selected_card.determineTarget(self)
          if(selected_card.condition(effect_target)):
            can_use_card = True
        else:
          can_use_card = True

      if(exec_selected):
        # Apply card effect
        end_target = selected_card.action(effect_target)
      else:
        # Just select played cards pile as end target, without executing the card action
        end_target = self.game.getPlayedCards()

      # Add played card to target stack
      end_target.add(self.hand.drawOne(selected_card_index))
      # Draw new card 
      self.hand.add(self.game.drawNewCards(1))
    
    else:
      printWarning("With your current hand, there are no possible moves.")
      action_index = printNestedMsg([
        "Please select how you would like to proceed:",
        ["Toss card ["+str(i)+": "+card.getName()+"] from your hand" for i, card in enumerate(self.hand.getCards())]+["Exchange all cards for new ones"]
      ], True)
      if(action_index < self.hand.length()):
        self.game.getPlayedCards().add(self.hand.drawOne(action_index))
        self.hand.add(self.game.drawNewCards(1))
      else:
        hand_amount = self.hand.length()
        self.game.getPlayedCards().add(self.hand.draw(hand_amount))
        self.hand.add(self.game.drawNewCards(hand_amount))


  def canMakeTurn(self) -> bool:
    """ Check whether the player can play any card in their hand.

    Returns:
        bool: True = Player can make a turn | False = No valid move
    """
    can_make_turn = False
    for card in self.hand.getCards():
      card_targets = card.getTargetList(self)

      for potential_target in card_targets:
        if card.condition(potential_target, print_error=False):
          can_make_turn = True
          break

    return can_make_turn


  def printPigs(self) -> None:
    """ Print pig cards and their attachments, of this player, to the console.
    """
    self.pigs.view()


  def addToHand(self, cards):
    """ Adds the passed cards to the players hand stack.

    Args:
        cards ([Card]): List of or single card
    """
    if type(cards) is not list:
      cards = [cards]

    for card in cards:
      self.hand.add(card)


  def resetPigs(self, amount):
    """ Sets the players pigs to a given number of new pig cards.

    Args:
        amount (int): Number of pig cards to create
    """
    self.pigs.clear()
    self.pigs.addNewCard("PigCard", amount)

    
  def shouldExecSelected(self):
    exec_card = printNestedMsg([
          "\nWould you like to execute the card, or just exchange it for a new one",
          ["Execute it", "Toss it"]
        ], True)
    return True if exec_card == 0 else False

  # Getter/Setter

  def getName(self) -> str:
    return self.name

  
  def getPigs(self) -> list:
    return self.pigs
  
  
  def setPigs(self, pigs) -> None:
    self.pigs = pigs


