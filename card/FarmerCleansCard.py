__author__     = "Schliewe Lisa-Marie, Sigrist Loris, Salustowicz Piotr"
__copyright__  = "Copyright 2022, Rainbow"
__credits__    = {"Schliewe Lisa-Marie": ["Implementation"], "Sigrist Loris": ["Implementation"], "Piotr Salustowicz": ["Implementation"],}
__license__    = "NO"
__version__    = "1.2"
__maintainer__ = "Piotr Salustowicz"
__email__      = "saluspio@students.zhaw.ch"
__status__     = "Waiting for review"
__description__= "This file contains the 'FarmerCleansCard' class. This class is build on top of the 'ActionCard' class."


from card.ActionCard import ActionCard
from Menu import printWarning
from card.PigCard import PigCard
from card.FarmerIsMadCard import FarmerIsMadCard


class FarmerCleansCard(ActionCard):

  def __init__(self, game) -> None:
    super().__init__(game)
    self.type = "FarmerCleansCard"
    self.target_self = False

    
  def action(self, target) -> None:
    target.setDirty(False)
    return self.game.getPlayedCards()

  
  def condition(self, target, print_error=True) -> bool:
    if(type(target) == PigCard and target.isDirty() and not target.hasChildOfType(FarmerIsMadCard)):
      return True
    elif(print_error):
      printWarning("FarmerCleansCard can only be applied to dirty pigs, that are not barn with the FarmerisMad card on top.")
    return False
    


