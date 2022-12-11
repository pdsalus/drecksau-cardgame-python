__author__     = "Schliewe Lisa-Marie, Sigrist Loris, Salustowicz Piotr"
__copyright__  = "Copyright 2022, Rainbow"
__credits__    = {"Schliewe Lisa-Marie": ["Implementation"], "Sigrist Loris": ["Implementation"], "Piotr Salustowicz": ["Implementation"],}
__license__    = "NO"
__version__    = "1.2"
__maintainer__ = "Sigrist Loris"
__email__      = "sigrilo1@students.zhaw.ch"
__status__     = "Waiting for review"
__description__= "Test file to check the funktionality of the game."


import unittest
from Game import Game
from Player import Player
from card.Card import Card

class GameTests(unittest.TestCase):
  
  def setUp(self) -> None:
    self.game = Game()
    # Manuel setup, because setup functions are currently also view function
    self.game.players = []
    self.game.players.append(Player(self.game, "test1"))
    self.game.players.append(Player(self.game, "test2"))
    self.game.handCardAmount = 3
    
  
  # Test pig distribution
  def test_pig_distribution_equal(self):
    self.game.distributePigs()
    self.assertEqual(self.game.getPlayers()[0].getPigs().length(), self.game.getPlayers()[1].getPigs().length(), "Players should have the same number of pigs")
   
  def test_pig_distribution_amount_two_player(self):
    self.game.distributePigs()
    self.assertEqual(self.game.getPlayers()[0].getPigs().length(), 5, "If there are two players, each should have two pigs.")
  
  def test_pig_distribution_amount_three_player(self):
    self.game.players.append(Player(self.game, "test3"))
    self.game.distributePigs()
    self.assertEqual(self.game.getPlayers()[0].getPigs().length(), 4, "If there are three players, each should have two pigs.")


  # Test action card distribution
  def test_played_cards_empty(self):
    self.game.setupBoardCards()
    self.assertEqual(self.game.getPlayedCards().length(), 0, "Played cards should initialize empty")

  def test_hand_card_equal(self):
    self.game.setupBoardCards()
    self.assertEqual(self.game.getPlayers()[0].hand.length(), self.game.getPlayers()[1].hand.length(), "Players should have the same number of cards in their hand")

  def test_hand_card_amount(self):
    self.game.setupBoardCards()
    self.assertEqual(self.game.getPlayers()[0].hand.length(), self.game.handCardAmount, "Players should have the configured amount (game.handCardAmount) of cards in their hand")

  
  # Test card actions
  def test_add_played_card(self):
    self.game.setupBoardCards()
    len_before = self.game.getPlayedCards().length()
    self.game.addPlayedCards(Card(self.game))
    self.assertEqual(self.game.getPlayedCards().length(), len_before+1, "AddPlayedCard should add a card to the played cards pile")



if __name__ == '__main__':
    unittest.main()