from card.Card import Card
from Menu import printNestedMsg, printError
from abc import abstractmethod

class ActionCard(Card):

  def __init__(self, game) -> None:
    super().__init__(game)
    self.target_self = True

  def execute(self, player) -> list:
    target = None
    while(not self.condition(target)):
      target = self.determineTarget(player)
    
    target = self.action(target)
    return target

  @abstractmethod
  def action(self, target):
    printError("Action method of card [" + self.__class__ + "] needs to be implemented")
  
  
  @abstractmethod
  def condition(self, target) -> bool:
    printError("Condition method of card [" + self.__class__ + "] needs to be implemented")


  def determineTarget(self, player):    
    # TODO like most inputs, these also needs hardening

    # Select player to apply card on
    if(self.target_self):
      selected_player = player
    else:
      selected_player_index = printNestedMsg([
        "Select a player, you would like to apply this card to",
        [player_item.getName() for player_item in self.game.getPlayers() if player != player_item]
      ], True)
      selected_player = self.game.getPlayers()[selected_player_index]
    
    # Select pig to apply card on
    selected_pig_index = printNestedMsg([
      "Select a pig, you would like to apply the effect to",
      #TODO Should have other method than getName
      [pig_item.getName() for pig_item in selected_player.getPigs().getCards()]
    ], True)
    selected_pig = selected_player.getPigs().getCards()[selected_pig_index]
      
    return selected_pig