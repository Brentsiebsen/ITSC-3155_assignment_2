import data
import sandwich_maker
from sandwich_maker import SandwichMaker
from cashier import Cashier


# Make an instance of other classes here
resources = data.resources
recipes = data.recipes
sandwich_maker_instance = sandwich_maker.SandwichMaker(resources)
cashier_instance = Cashier()



def main():
    while True:
        choice = input("What would you like? (small/ medium/ large/ off/ report)")
        if choice == "off":
            exit()
        elif choice == "report":
            bread = resources["bread"]
            ham = resources["ham"]
            cheese = resources["cheese"]
            print("Bread:", bread)
            print("Ham:", ham)
            print("Cheese:", cheese)
        elif choice == "small" or choice == "medium" or choice == "large":
            ingredients = recipes[choice]["ingredients"]
            if not sandwich_maker_instance.check_resources(ingredients):
                exit()

            coins = cashier_instance.process_coins()
            cost = recipes[choice]["cost"]
            if not cashier_instance.transaction_result(coins, cost):
                exit()
            sandwich_maker_instance.make_sandwich(choice, recipes[choice]["ingredients"])


if __name__=="__main__":
    main()