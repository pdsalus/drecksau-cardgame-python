
from __future__ import annotations
from card.Stack import Stack 
import re
from abc import ABC, abstractmethod


class Card(ABC):
  def __init__(self, game) -> None:
    self.type = None
    self.game = game
    self.children = Stack()
  
  def execute(self) -> bool:

    target = self.determineTarget()
    condition_check = self.condition(target)
    if(len(condition_check) == 0):
      self.action(target)
      return True
    else:
      print(condition_check)
      return False
    

  @abstractmethod
  def action(self, target) -> None:
    pass
  
  
  @abstractmethod
  def condition(self, target) -> str:
    pass

  def printName(self) -> None:
    print(self.type)
    print(" ".join(re.split("[A-Z]", self.type)))
    #if(self.children)

  def determineTarget(self) -> Card:    
    # TODO like most inputs, these also needs hardening

    # Select player to apply card on
    print("Select a player which has pig, you would like to apply this card to")
    selected_player_n = -1
    while(selected_player_n<0 or selected_player_n>len(self.game.getPlayers())):
      # Print available players
      for i, player in enumerate(self.game.getPlayers()):
        print(str(i)+": ", player.getName())
      
      input_data = input()
      if(input_data.isnumeric()):
        selected_player_n = int(input_data)
    selected_player = self.game.getPlayers()[selected_player_n]

    # Select pig to apply card on
    if(len(selected_player.getPigs())>0):
      selected_pig_n = -1
      while(selected_pig_n<0 or selected_pig_n>len(selected_player.getPigs())):
        pass
      
    return None
  



