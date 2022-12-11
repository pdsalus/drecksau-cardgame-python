__author__     = "Schliewe Lisa-Marie, Sigrist Loris, Salustowicz Piotr"
__copyright__  = "Copyright 2022, Rainbow"
__credits__    = {"Schliewe Lisa-Marie": ["Implementation"], "Sigrist Loris": ["Implementation"], "Piotr Salustowicz": ["Implementation"],}
__license__    = "NO"
__version__    = "1.2"
__maintainer__ = "Sigrist Loris"
__email__      = "sigrilo1@students.zhaw.ch"
__status__     = "Waiting for review"
__description__= "File containing the 'ActionCard' class. This class is build up on the 'card' class and all action cards are further subclasses of this class."


from card.Card import Card
from Menu import printNestedMsg, printError
from abc import abstractmethod


class ActionCard(Card):

  def __init__(self, game) -> None:
    super().__init__(game)
    self.target_self = True


  @abstractmethod
  def action(self, target):
    """ Execute action the card performs on other cards and end target determination.

    Args:
        target (Card): Target the cards should be applied on

    Returns:
        Stack: End target, where the card will be placed after executing the action
    """
    printError("Action method of card [" + self.__class__ + "] needs to be implemented")
  
  
  @abstractmethod
  def condition(self, target, print_error=True) -> bool:
    """ Checks if the card can be applied on a given target.

    Args:
        target (Card): Target the cards should be applied on

    Returns:
        bool: Whether the card can be used on the given target
    """
    printError("Condition method of card [" + self.__class__ + "] needs to be implemented")


  def determineTarget(self, player):
    """ Selection of a target, the card should be applied on.

    Args:
        player (Player): Player which used the card

    Returns:
        Card: Targeted card
    """
    # TODO like most inputs, these also needs hardening

    # Select player to apply card on
    if(self.target_self):
      selected_player = player
    elif(len(self.game.getPlayers()) == 2):
      selected_player = [p for p in self.game.getPlayers() if player != p][0]
    else:
      selected_player_index = printNestedMsg([
        "\nSelect a player, you would like to apply this card to",
        [player_item.getName() for player_item in self.game.getPlayers() if player != player_item]
      ], True)
      selected_player = self.game.getPlayers()[selected_player_index] 
      # Make sure the player at selected index is not the executing player
      selected_player = self.game.getPlayers()[selected_player_index+1] if player == selected_player else selected_player 
    
    # Select pig to apply card on
    selected_pig_index = printNestedMsg([
      "\nSelect a pig, you would like to apply the effect to",
      #TODO Should have other method than getName
      [pig_item.getInfo() for pig_item in selected_player.getPigs().getCards()]
    ], True)
    selected_pig = selected_player.getPigs().getCards()[selected_pig_index]
      
    return selected_pig


  def getTargetList(self, player) -> list:
        
    # Return None if card doesn't need a target
    if self.condition(None, print_error=False):
      return [None]

    # Return list of players pigs if player is themself the target
    if self.target_self:
      return player.getPigs().getCards()

    # Concat list of all players pigs if they are the target 
    else:
      target_list = []
      for player_item in self.game.getPlayers():
        if(player_item != player):
          target_list = target_list + player_item.getPigs().getCards()
      
      return target_list

    