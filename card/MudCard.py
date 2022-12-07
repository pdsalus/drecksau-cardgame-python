from card.ActionCard import ActionCard

class MudCard(ActionCard):

  def __init__(self, game) -> None:
    super().__init__(game)
    self.type = "MudCard"

  def action(self, target) -> None:
    pass

  def condition(self, target) -> str:
    return ""

