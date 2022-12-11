__author__     = "Schliewe Lisa-Marie, Sigrist Loris, Salustowicz Piotr"
__copyright__  = "Copyright 2022, Rainbow"
__credits__    = {"Schliewe Lisa-Marie": ["Implementation"], "Sigrist Loris": ["Implementation"], "Piotr Salustowicz": ["Implementation"],}
__license__    = "NO"
__version__    = "1.2"
__maintainer__ = "Piotr Salustowicz"
__email__      = "saluspio@students.zhaw.ch"
__status__     = "Waiting for review"
__description__= "This file contains the 'LightningRodCard' class. This class is build on top of the 'ActionCard' class."


from card.ActionCard import ActionCard
from card.PigCard import PigCard
from card.BarnCard import BarnCard
from Menu import printWarning


class LightningRodCard(ActionCard):
  
  def __init__(self, game) -> None:
    super().__init__(game)
    self.type = "LightningRodCard"

    
  def action(self, target):
    return target.getChildren()

  
  def condition(self, target, print_error=True) -> bool:
    if(type(target) == PigCard and target.hasChildOfType(BarnCard) and not target.hasChildOfType(LightningRodCard)):
      return True
    elif(print_error):
      printWarning("LightningRod card can only be applied to pigs, that are in a barn and the barn does not have a LightningRod already.")
    return False


