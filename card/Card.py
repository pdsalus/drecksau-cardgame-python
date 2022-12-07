
from __future__ import annotations
import card.Stack as stack_module 
import re


class Card:
  def __init__(self, game) -> None:
    self.type = None
    self.game = game
    self.children = stack_module.Stack(self.game)
  
 

  def printName(self) -> None:
    print(" ".join(re.split("(?=[A-Z])", self.type)).strip())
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
  



