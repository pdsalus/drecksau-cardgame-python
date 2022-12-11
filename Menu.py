__author__     = "Schliewe Lisa-Marie, Sigrist Loris, Salustowicz Piotr"
__copyright__  = "Copyright 2022, Rainbow"
__credits__    = {"Schliewe Lisa-Marie": ["Implementation"], "Sigrist Loris": ["Implementation"], "Piotr Salustowicz": ["Implementation"],}
__license__    = "NO"
__version__    = "1.2"
__maintainer__ = "Schliewe Lisa-Marie"
__email__      = "schlilis@students.zhaw.ch"
__status__     = "Waiting for review"
__description__= "File containing the main print funktions of the game."


import os


def select(range) -> int:
  """
  ???
  """
  minimum = 0 if type(range)==int or (type(range)==list and len(range)==1) else range[0]
  if(type(range)==int):
    maximum = range
  elif(type(range)==list and len(range)==1):
    maximum = range[0]
  else:
    maximum = range[1]

  selection = None
  while(selection == None):
    raw_input = str(input("Select a number between "+str(minimum)+" and "+str(maximum)+"\n:"))

    if(raw_input.isnumeric() and int(raw_input)>=minimum and int(raw_input)<=maximum):
      selection = int(raw_input)
    else:
      printWarning("Selection is invalid. Please select a valid input")

  return selection

  
def printNestedMsg(msg, is_select=False, level=0) -> int:
  """
  ???
  """
  if(type(msg) == list):
    #if level==0:
      #clear_console()
    for i, item in enumerate(msg):
      if(type(item) == list):
        printNestedMsg(item, True if is_select and level==0 else False, level+1)
      else:
        print(("  "*level) + (str(i)+": " if is_select and level==1 else "") + str(item)) 
    if(is_select and level==0):
      return select(len(msg[1])-1)
  else:
    printError("Expected a List of messages to print")

  return None


def clear_console() -> None:
  """
  ???
  """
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
import sys, tty # Oh nooo more imports that are not from the main course. We have to atleast explain what thay do and why we used them. Can it work with out?

def getch():
    """
    ???
    """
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
