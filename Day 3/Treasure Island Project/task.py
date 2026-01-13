print("Welcome to the Treasure Island")
print("Find your way back home")
choice1 = input('You\'re at a crossraod. Where do you go next? Left or Right?\n').lower()

if choice1 == "left":
    choice2 = input("Swim or wait?\n").lower()

    if choice2 == "wait":
        choice3 = input("door")

        if choice3 == "red":
            print("fire - GAme Over")

        elif choice3 == "yellow":
            print("Du hast das Gold")

        elif choice3 == "blue":
            print("Animal Feast")

        else:
            print("Bomb detonated, Bond")

    else:
        print("You got attacked")








