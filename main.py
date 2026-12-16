import mouse
import keyboard
import time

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

def save(writeto, whatwrite):
    try:
        with open(writeto, "w") as file:
            file.write(whatwrite)
    except Exception as err:
        print(err)

def load(readwhere):
    with open(readwhere, "r") as file:
        return file.read()


def selectkey(): # Select the key for ending the autoclicking. (DONE)
    global end_key
    print("Please select a key.")
    key = keyboard.read_key()
    print("<python>: Selected key" + key)
    print("Is this the key that you wanted to select? (Y/N/END)")
    x = input("<python>: ")
    if x == "Y":
        print("Saving key...")
        end_key = key
        save("END_KEY.txt", key)
    if x == "N":
        print("Restarting...")
        selectkey()
    if x == "END":
        print("END SELECT_END_KEY")
    if x != "Y" or x != "N" or x != "End":
        print("Incorrect option.")
        print("END SELECT_END_KEY")

end_key = load("END_KEY.txt")

print("\nWhat would you like to do?")
print("START_LEFT   START_RIGHT   SELECT_END_KEY   QUIT   CREDITS")
x = input("<python>: ").upper()


while True:
    global x
    if x == "START_LEFT":
        print("Activating in 3 seconds...")
        time.sleep(3)
        mouse.click("left")
    if x == "START_RIGHT":
        print("Activating in 3 seconds...")
        time.sleep(3)
        start("right")
    if x == "QUIT":
        print("Quiting program...")
        break
    if x == "CREDITS":
        print("Made by HatchiDEV.")
    if x == "SELECT_END_KEY":
        selectkey()

    print(keyboard.read_key())
    if keyboard.read_key() == "a":
        break
