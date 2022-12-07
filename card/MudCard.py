from card.Card import Card

class MudCard(Card):

  def __init__(self, game) -> None:
    super().__init__(game)
    self.type = "MudCard"

  def action(self, target) -> None:
    pass

  def condition(self, target) -> str:
    return ""

