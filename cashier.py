class Cashier:
    def __init__(self):
        pass

    def process_coins(self):
        print("Please enter money below:\n")
        dollars = int(input("How many dollars?: "))
        half_dollars = int(input("How many half dollars?: "))
        quarters = int(input("How many quarters?: "))
        nickels = int(input("How many nickels?: "))
        total_money = (dollars * 100 + half_dollars * 50 + quarters * 25 + nickels * 5)
        total_money = total_money / 100
        return total_money

    def transaction_result(self, coins, cost):
        if coins > cost:
            change = coins - cost
            print("here is ", change, " in change")
            return True
        elif coins < cost:
            print("not enough money")
            return False
        elif coins == cost:
            return True