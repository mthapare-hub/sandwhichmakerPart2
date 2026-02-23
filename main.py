import data
from sandwich_maker import SandwichMaker
from cashier import Cashier

# Make an instance of other classes here
resources = data.resources
recipes = data.recipes
sandwich_maker_instance = SandwichMaker(resources)
cashier_instance = Cashier()


def main():
    sandwhichSize = ""

    while sandwhichSize != "off":
        sandwhichSize = input("What would you like? (small/ medium/ large/ off/ report)")
        if sandwhichSize == "off":
            continue

        if sandwhichSize not in ["small", "medium", "large", "report"]:
            print("please enter one of our options above.")
            continue

        if sandwhichSize == "report":
            for ingredients in sandwich_maker_instance.machine_resources:
                print(ingredients + ": " + str(sandwich_maker_instance.machine_resources[ingredients]))
            continue
        if sandwich_maker_instance.check_resources(recipes[sandwhichSize]["ingredients"]):
            if cashier_instance.transaction_result(cashier_instance.process_coins(), recipes[sandwhichSize]["cost"]):
                sandwich_maker_instance.make_sandwich(sandwhichSize, recipes[sandwhichSize]["ingredients"])

if __name__=="__main__":
    main()
