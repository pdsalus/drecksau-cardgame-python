__author__     = "Schliewe Lisa-Marie, Sigrist Loris, Salustowicz Piotr"
__copyright__  = "Copyright 2022, Rainbow"
__credits__    = {"Schliewe Lisa-Marie": ["Implementation"], "Sigrist Loris": ["Implementation"], "Piotr Salustowicz": ["Implementation"],}
__license__    = "NO"
__version__    = "1.2"
__maintainer__ = "Schliewe Lisa-Marie"
__email__      = "schlilis@students.zhaw.ch"
__status__     = "Waiting for review"

from card.ActionCard import ActionCard
from Menu import printWarning
from card.PigCard import PigCard

class MudCard(ActionCard):

  def __init__(self, game) -> None:
    super().__init__(game)
    self.type = "MudCard"

  def action(self, target) -> None:
    """ Description in the ActionCard class
    """
    target.setDirty(True)
    return self.game.getPlayedCards()

  def condition(self, target) -> bool:
    """ Description in the ActionCard class
    """
    if(type(target) == PigCard and not target.isDirty()):
      return True
    else:
      printWarning("Mud Card can only be applied to clean pigs")
    return False
    


