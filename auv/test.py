import keyboard
import time

def main():
    time.sleep(30)
    
    #keyboard.press('j') #decend
    #time.sleep(2)
    #keyboard.release('j')

    #keyboard.press('x')
    #time.sleep(1)
    #keyboard.release('x')

    keyboard.press('w') #forward
    time.sleep(3)
    keyboard.release('w')

    keyboard.press('x')
    time.sleep(1)
    keyboard.release('x')
 
    keyboard.press('d') #left yaw
    time.sleep(1)
    keyboard.release('d')

    keyboard.press('x')
    time.sleep(1)
    keyboard.release('x')

    keyboard.press('w') #forward
    time.sleep(3)
    keyboard.release('w')

    keyboard.press('x')
    time.sleep(1)
    keyboard.release('x')

    keyboard.press('k') #ascend
    time.sleep(1)
    keyboard.release('k')

    print('Test Complete')

    keyboard.press_and_release('v')

    print('Shutting Down..')

