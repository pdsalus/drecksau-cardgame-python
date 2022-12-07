
from Game import Game


game = Game()

game.reset()

while(game.isRunning()):
  game.play()
