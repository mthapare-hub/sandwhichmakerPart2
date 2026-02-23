class Cashier:
    def __init__(self):
        pass

    def process_coins(self):
        """Returns the total calculated from coins inserted.
           Hint: include input() function here, e.g. input("how many quarters?: ")"""
        dollars = float(input("How many large dollars?: "))
        half_dollars = float(input("How many half dollars?: ")) * .50
        quarters = float(input("How many quarters?: ")) * .25
        nickel = float(input("How many nickels?: ")) * .05
        total = dollars + half_dollars + quarters + nickel

        return total

    def transaction_result(self, coins, cost):
        """Return True when the payment is accepted, or False if money is insufficient.
           Hint: use the output of process_coins() function for cost input"""
        if cost > coins:
            print("sorry that is not enough money, it costs: " + str(cost) + " and you provided: " + str(
                coins) + " we've refunded your money.")
            return False
        elif cost < coins:
            print("Thanks! Here is your change of $" + str(coins - cost))

        return True
