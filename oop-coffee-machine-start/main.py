from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

Maker = CoffeeMaker()
my_money_machine = MoneyMachine()
my_money_machine.report()
coffee_menu = Menu()


machine_on = True
brewing = True
while machine_on:
    options = coffee_menu.get_items()
    make_choice = input(f"What would you like? ({options})")
    if make_choice == "off":
        machine_on = False
    elif make_choice == "report":
        Maker.report()
        my_money_machine.report()
    else:
        brewing = True
    while brewing:
        coffee = coffee_menu.find_drink(make_choice)
        if Maker.is_resource_sufficient(coffee):
            if my_money_machine.make_payment(coffee.cost):
                make_order = Maker.make_coffee(coffee)
                brewing = False
            else:
                brewing = False
                print("Try again with the correct amount")
        else:
            brewing = False

