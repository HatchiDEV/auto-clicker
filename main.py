import mouse
import keyboard
import time

end_key = "NONE"

print("Auto-Clicker 1.0v")
print("Made by HatchiDEV.")
print("CTRL+C to exit")

#mouse.click("left")

def start(whatbutton):
    print("Activating in 3 seconds...")
    time.sleep(3)
    while True:
        mouse.click("left")
        time.sleep(0.1)
        if keyboard.read_key() == "a":
            break

    print("Going back...")

def selectkey(): # Select the key for ending the autoclicking.
    print("Please select a key.")
    key = keyboard.read_key()
    print("<python>: Selected key" + key)
    print("Is this the key that you wanted to select? (Y/N/END)")
    x = input("<python>: ")
    if x == "Y":
        print("Saving key...")
        # Finish saving program
    if x == "N":
        print("Restarting...")
        selectkey()
    if x == "END":
        print("END SELECT_END_KEY")
    if x != "Y" or x != "N" or x != "End":
        print("Incorrect option.")
        print("END SELECT_END_KEY")

print("\nWhat would you like to do?")
print("START_LEFT   START_RIGHT   SELECT_END_KEY   QUIT   CREDITS") = ixnput("<python>: ").upper()


while True:
    global x
    if x == "START_LEFT":
        print("Activating in 3 seconds...")
        time.sleep(3)
        mouse.click("left")
    if x == "START_RIGHT":
        start("right")
    if x == "QUIT":
        break
    if x == "CREDITS":
        print("Made by HatchiDEV.")
    if x == "SELECT_END_KEY":
        selectkey()

    print(keyboard.read_key())
    if keyboard.read_key() == "a":
        break
