import mouse
import time
import keyboard




while True: # test this (does not work on Mac)
    mouse.click("left")
    print("1")
    if keyboard.is_pressed('q'):  # works
        break
    time.sleep(0.1)




