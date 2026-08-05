from art import logo
from menu import MENU,resources
from colorama import Fore, init

init(autoreset=True)

YELLOW = Fore.LIGHTYELLOW_EX
BROWN = Fore.LIGHTRED_EX
BLUE = Fore.LIGHTCYAN_EX
GREEN = Fore.LIGHTGREEN_EX
RED = Fore.LIGHTRED_EX
print(YELLOW + logo)

def is_resource_sufficient(order_ingredients):
    """Returns True when order can be made,False if ingredients are insufficient."""
    is_enough = False
    for item in order_ingredients:
        if order_ingredients[item] >= resources[item]:
            print(BLUE+f"Sorry, {item} is not enough!")
            return False
    return True

def process_coins():
    """Returns the total amount of coins."""
    print("Please insert coins")
    total=int(input("How much quarters you have?"))*0.25
    total+=int(input("How much dimes you have?"))*0.1
    total+=int(input("How much nickles you have?"))*0.05
    total+=int(input("How much pennies you have?"))*0.01
    return total

def is_payment_successful(money_received,drink_cost):
    """Returns True when payment is successful."""
    global profit
    if money_received >= drink_cost:
       change=round(money_received-drink_cost,2)
       print(f"Your change is ${change}")
       profit+=drink_cost
       return True
    else:
       print(RED+"Sorry, that's not enough money!\n Your money is REFUNDED")
       return False

def make_coffee(drink_name,order_ingredients):
    """Deduct the required ingredients from the resources."""
    for item in order_ingredients:
        resources[item] -= order_ingredients[item]
    print(YELLOW+f"Here is your coffee {drink_name} ENJOY")

profit=0
should_continue = True
print("☕ Welcome to the Coffee Machine ☕")
while should_continue:
 choice = input("""
Available Drinks:
 • Espresso
 • Latte
 • Cappuccino
Enter your choice:""").lower()


 if choice=="off":
    print(RED+"\n☕ Coffee Machine is now OFF.")
    print("Thank you for visiting. See you next time!")
    should_continue=False
 elif choice=="report":
    print(BLUE+f"💧Water: {resources['water']}ml")
    print(BLUE+f"🥛Milk: {resources['milk']}ml")
    print(BLUE+f"☕Coffee: {resources['coffee']}g")
    print(BLUE+f"💰Money: ${profit}")
    print("\n" * 2)
 elif choice in MENU:
    drink=MENU[choice]
    if is_resource_sufficient(drink["ingredients"]):
        payment=process_coins()
        if is_payment_successful(payment,drink["cost"]):
           make_coffee(choice,drink["ingredients"])
else:
    print("Invalid choice. Please choose espresso, latte, cappuccino, report, or off.")







#               choose(choice)
#
#       elif choice == "cappuccino":
#           if check_resources(cappuccino):
#               choose(choice)
