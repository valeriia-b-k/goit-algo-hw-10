import pulp


def main():
    model = pulp.LpProblem("Beverage_Production_Optimization", pulp.LpMaximize)

    lemonade = pulp.LpVariable("Lemonade", lowBound=0, cat="Integer")
    juice = pulp.LpVariable("Fruit_Juice", lowBound=0, cat="Integer")

    model += lemonade + juice, "Total_Products"

    model += 2 * lemonade + 1 * juice <= 100, "Water_Limit"

    model += 1 * lemonade <= 50, "Sugar_Limit"

    model += 1 * lemonade <= 30, "Lemon_Juice_Limit"

    model += 2 * juice <= 40, "Fruit_Puree_Limit"

    model.solve()

    print("Status:", pulp.LpStatus[model.status])

    print(f"Lemonade = {int(pulp.value(lemonade))}")
    print(f"Fruit Juice = {int(pulp.value(juice))}")
    print("Total products =", int(pulp.value(model.objective)))

    used_water = 2 * int(pulp.value(lemonade)) + 1 * int(pulp.value(juice))
    used_sugar = int(pulp.value(lemonade))
    used_lemon_juice = int(pulp.value(lemonade))
    used_puree = 2 * int(pulp.value(juice))

    print("\nResource usage:")
    print(f"Water: {used_water}/100")
    print(f"Sugar: {used_sugar}/50")
    print(f"Lemon juice: {used_lemon_juice}/30")
    print(f"Fruit puree: {used_puree}/40")


if __name__ == "__main__":
    main()
