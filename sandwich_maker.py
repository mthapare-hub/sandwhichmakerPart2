
class SandwichMaker:
    def __init__(self, resources):
        self.machine_resources = resources

    def check_resources(self, ingredients):
        """Returns True when order can be made, False if ingredients are insufficient."""
        for ingredient in ingredients:
            """print(ingredient + ": " + str(ingredients[ingredient]))"""
            if ingredients[ingredient] > self.machine_resources[ingredient]:
                print("Sorry we do not have enough " + ingredient)
                return False

        return True

    def make_sandwich(self, sandwich_size, order_ingredients):
        """Deduct the required ingredients from the resources.
           Hint: no output"""
        for ingredient in order_ingredients:
            self.machine_resources[ingredient] -= order_ingredients[ingredient]

        print(sandwich_size + " sandwich is ready. Bon appetit!")