import os
import time
import random

# COLORS
RED = '\033[91m'
GREEN = '\033[92m'
CYAN = '\033[96m'
YELLOW = '\033[93m'
RESET = '\033[0m'

health = 100
inventory = []

# SOUND
def beep():
    print('\a')

# COOL TYPING EFFECT
def slow(text):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(0.03)
    print()

# CLEAR SCREEN
def clear():
    os.system('clear')

# INTRO
clear()
beep()

slow(CYAN + """
▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
     CYBER ESCAPE
▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
""" + RESET)

name = input(YELLOW + "Enter your hacker name: " + RESET)

slow(GREEN + f"\nWelcome, Agent {name}..." + RESET)
time.sleep(1)

slow("Loading secret systems...")
time.sleep(1)

clear()

# START
slow(CYAN + "You wake up inside a hacked underground server." + RESET)
slow("Red warning lights flash around you.")

print("\n1. Search the room")
print("2. Open the steel door")
print("3. Run away")

choice = input("\nChoose: ")

# ROOM SEARCH
if choice == "1":

    slow("\nYou search the room...")
    time.sleep(1)

    inventory.append("Laser Key")
    beep()

    slow(GREEN + "You found a Laser Key!" + RESET)

    print("\nA robot attacks!")

    robot = random.randint(20, 50)

    slow(f"The robot deals {robot} damage!")

    health -= robot

    print(f"\nHealth: {health}")

    if health <= 0:
        slow(RED + "\nYOU DIED." + RESET)
    else:
        slow(GREEN + "\nYou destroyed the robot!" + RESET)

        print("\n1. Escape elevator")
        print("2. Secret tunnel")

        path = input("\nChoose: ")

        if path == "1":
            slow(GREEN + "\nMISSION SUCCESS!" + RESET)
            slow("You escaped the cyber facility.")
        else:
            slow(RED + "\nTunnel collapses!")
            slow("GAME OVER")

# DOOR
elif choice == "2":

    slow("\nThe steel door opens slowly...")
    beep()

    slow(RED + "\nA giant security machine appears!" + RESET)

    print("\n1. Fight")
    print("2. Hack system")

    action = input("\nChoose: ")

    if action == "1":

        damage = random.randint(40, 90)
        health -= damage

        slow(f"\nMachine hits you for {damage} damage!")

        if health <= 0:
            slow(RED + "\nYOU WERE DESTROYED." + RESET)
        else:
            slow(GREEN + "\nYou survived and escaped!" + RESET)

    else:
        success = random.choice([True, False])

        if success:
            slow(GREEN + "\nHack successful!" + RESET)
            slow("Security system disabled.")
            slow("YOU WIN!")
        else:
            slow(RED + "\nHack failed!" + RESET)
            slow("Alarm triggered.")
            slow("GAME OVER")

# RUN
elif choice == "3":
    slow("\nYou try to run away...")
    time.sleep(1)

    slow(RED + "\nSnipers detected you." + RESET)
    slow("GAME OVER")

else:
    slow(RED + "\nInvalid choice." + RESET)

print(CYAN + "\nThanks for playing CYBER ESCAPE!" + RESET)

