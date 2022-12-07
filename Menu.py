import keyboard
import os


def select(desc, options) -> int:
  selection = 0
  confirmed = False

  while(selection == None or not confirmed):
    clear_console()
    print(desc)
    for i, option in enumerate(options):
      print("->" if i==selection else "", i, ": ", option)

    while True:
      key = getch()
      print("key", key)
      if key == "A":
        selection = selection-1 if selection-1>=0 else len(options)-1
        break
      elif key == "B":
        selection = selection+1 if selection+1<len(options) else 0
        break
      elif key == "+" or key == "q":
        break
      


def clear_console() -> None:
  os.system('cls') if os.name in ('nt', 'dos') else os.system('clear')


def printWarning(msg:str) -> None:
    """Prints yellow warning text to console
    Args:
        msg (str): _description_
    """
    print("\033[0;33m\nWARNING: "+msg+"\n\033[0;0m")
  

def printError(msg:str) -> None:
  """Prints red error text to console
  Args:
      msg (str): _description_
  """
  print("\033[0;31m\nERROR: "+msg+"\n\033[0;0m")


import termios
import sys, tty
def getch():
    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)
    try:
        tty.setraw(fd)
        ch = sys.stdin.read(1)
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
    return ch





if __name__ == "__main__":
  select("test titel", ["option1", "option2", "option3"])