__author__     = "Schliewe Lisa-Marie, Sigrist Loris, Salustowicz Piotr"
__copyright__  = "Copyright 2022, Rainbow"
__credits__    = {"Schliewe Lisa-Marie": ["Implementation"], "Sigrist Loris": ["Implementation"], "Piotr Salustowicz": ["Implementation"],}
__license__    = "NO"
__version__    = "1.2"
__maintainer__ = "Piotr Salustowicz"
__email__      = "saluspio@students.zhaw.ch"
__status__     = "Waiting for review"
__description__= "This file contains the 'LightningCard' class. This class is build on top of the 'ActionCard' class."


from card.ActionCard import ActionCard
from Menu import printWarning
from card.PigCard import PigCard
from card.BarnCard import BarnCard
from card.FarmerIsMadCard import FarmerIsMadCard
from card.LightningRodCard import LightningRodCard


class LightningCard(ActionCard):

  def __init__(self, game) -> None:
    super().__init__(game)
    self.type = "LightningCard"
    self.target_self = False

    
  def action(self, target) -> None:
    self.game.getPlayedCards().add(target.getChildren().drawOneOfType(BarnCard))
    
    if(target.hasChildOfType(FarmerIsMadCard)):
      self.game.getPlayedCards().add(target.getChildren().drawOneOfType(FarmerIsMadCard))
    
    return self.game.getPlayedCards()

  
  def condition(self, target, print_error=True) -> bool:
    if(type(target) == PigCard and target.hasChildOfType(BarnCard) and not target.hasChildOfType(LightningRodCard)):
      return True
    elif(print_error):
      printWarning("LightningCard can only be applied to a barn without a LightingRod.")
    return False

