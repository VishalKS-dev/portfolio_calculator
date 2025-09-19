import os
from colorama import Fore, Style  # For colorful console output
import math                       # For square root calculations

# Clear console screen
os.system("cls")

# List to store calculation history
history = []

# Function to save history to a text file
def save_history():
    with open("calc_history.txt", "w") as f:
        for item in history:
            f.write(item + "\n")  # Each calculation on a new line

# Function to display result in green color
def result(res):
    print(Fore.GREEN + f"Result: {res}" + Style.RESET_ALL)
    print()

# Function to get two numbers from user input
def getnumbers():
    x = float(input(f"Enter first {Fore.LIGHTYELLOW_EX + Style.BRIGHT}number:{Style.RESET_ALL} "))
    print()
    y = float(input(f"Enter second {Fore.LIGHTYELLOW_EX + Style.BRIGHT}number:{Style.RESET_ALL} "))
    print()
    return x, y

# Function to get single number input (for square root, etc.)
def get_single_number():
    x = float(input(f"Enter a {Fore.LIGHTYELLOW_EX + Style.BRIGHT}number:{Style.RESET_ALL} "))
    print()
    return x

# Mathematical operations
def add(x, y): return x + y
def sub(x, y): return x - y
def mul(x, y): return x * y
def div(x, y): return x / y if y != 0 else "Error: Divide by 0"
def percent(x, y): return (x * y)/100
def sq_root(x): return math.sqrt(x)

# Main loop
while True:
    os.system("cls")  # Clear screen for each iteration

    # Display menu
    print(f"""{Fore.LIGHTMAGENTA_EX + Style.BRIGHT}
1. Addition 
2. Subtraction
3. Multiplication
4. Division 
5. Percentage
6. Square Root
7. View History
8. Exit
{Style.RESET_ALL}""")

    choice = input(f"Enter your {Fore.YELLOW + Style.BRIGHT}choice :{Style.RESET_ALL} ")
    os.system("cls")

    # Addition
    if choice == '1':
        x, y = getnumbers()
        res = add(x, y)
        result(res)
        history.append(f"{x} + {y} = {res}")

    # Subtraction
    elif choice == '2':
        x, y = getnumbers()
        res = sub(x, y)
        result(res)
        history.append(f"{x} - {y} = {res}")

    # Multiplication
    elif choice == '3':
        x, y = getnumbers()
        res = mul(x, y)
        result(res)
        history.append(f"{x} * {y} = {res}")

    # Division
    elif choice == '4':
        x, y = getnumbers()
        res = div(x, y)
        result(res)
        history.append(f"{x} / {y} = {res}")

    # Percentage
    elif choice == '5':
        x, y = getnumbers()
        res = percent(x, y)
        result(res)
        history.append(f"{y}% of {x} = {res}")

    # Square Root
    elif choice == '6':
        x = get_single_number()
        res = sq_root(x)
        result(res)
        history.append(f"√{x} = {res}")

    # View History
    elif choice == '7':
        print(Fore.CYAN + Style.BRIGHT + "\nCalculation History:\n" + Style.RESET_ALL)
        if len(history) == 0:
            print("No calculations yet!\n")
        else:
            for item in history:
                print(item)
            print()
        save_history()  # Save history to file

    # Exit
    elif choice == '8':
        print(Fore.RED + Style.BRIGHT + "\nExiting Calculator... Bye!" + Style.RESET_ALL)
        save_history()  # Save history before exit
        break

    # Invalid Choice
    else:
        print(Fore.RED + Style.BRIGHT + "\nInvalid Choice! Please choose available options." + Style.RESET_ALL)
        print()

    # Ask user if they want to continue
    y_n = input(f"Do you want to {Fore.YELLOW + Style.BRIGHT}continue{Style.RESET_ALL}? y/n: ").lower()
    if y_n != "y":
        save_history()  # Save history before exit
        break
