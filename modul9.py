import os 
import time 
import msvcrt
from colors import bcolors

def clear (): 
    os.system ("cls")

clear ()
print( bcolors.BLUE + "Hej och välkommen till mitt program " + bcolors.DEFAULT)
time.sleep (1)

print ( bcolors.GREEN + "Väntar på att perogram ska starta ... " + bcolors.DEFAULT)
time.sleep(2)
clear()

for i in range(3): 
    print("Steg", i + 1 )
    time.sleep(1)
    clear()
    
