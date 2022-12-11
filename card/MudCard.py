__author__     = "Schliewe Lisa-Marie, Sigrist Loris, Salustowicz Piotr"
__copyright__  = "Copyright 2022, Rainbow"
__credits__    = {"Schliewe Lisa-Marie": ["Implementation"], "Sigrist Loris": ["Implementation"], "Piotr Salustowicz": ["Implementation"],}
__license__    = "NO"
__version__    = "1.2"
__maintainer__ = "Sigrist Loris"
__email__      = "sigrilo1@students.zhaw.ch"
__status__     = "Waiting for review"
__description__= "This file contains the 'MudCard' class. This class is build on top of the 'ActionCard' class."


from card.ActionCard import ActionCard
from Menu import printWarning
from card.PigCard import PigCard


class MudCard(ActionCard):

  def __init__(self, game) -> None:
    super().__init__(game)
    self.type = "MudCard"

    
  def action(self, target) -> None:
    target.setDirty(True)
    return self.game.getPlayedCards()

  
  def condition(self, target, print_error=True) -> bool:
    if(type(target) == PigCard and not target.isDirty()):
      return True
    elif(print_error):
      printWarning("Mud card can only be applied to clean pigs.")
    return False
    


