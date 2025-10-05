def print_menu():
    print("\nTaco Palace Menu")
    print("1. Taco - $2.50")
    print("2. Burrito - $3.75")
    print("3. Nachos - $4.25")
    print("4. Soft Drink - $1.95")
    print("5. Quit")

print("Welcome to Taco Palace, please view the menu below and enter the number that represents your selection.")

orders = []
total = 0.0
choice = 0

while choice != 5:
    print_menu()
    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("You have selected a Taco.")
        orders.append("Taco")
        total = total + 2.50
    elif choice == 2:
        print("You have selected a Burrito.")
        orders.append("Burrito")
        total = total + 3.75
    elif choice == 3:
        print("You have selected Nachos.")
        orders.append("Nachos")
        total = total + 4.25
    elif choice == 4:
        print("You have selected a Soft Drink.")
        orders.append("Soft Drink")
        total = total + 1.95
    elif choice == 5:
        print("Thanks for ordering at Taco Palace!")
    else:
        print("That’s not on the menu. Try again.")

print("\nYou ordered:", orders)
print("Your total is: $", round(total, 2))