"""
inputs we need from the user:

total rent
total food
total electricity units spent
charge per unit
water charges
wifi charges
misc expenses

output:
Total monthly expenses:

"""
rent = int(input("Rent per month: "))
food = int(input("Total expenses on food: "))
electricity_units = int(input("Units of electricity consumed: "))
per_unit_cost = int(input("Per unit cost of electricity: "))
water = int(input("Water charges: "))
wifi = int(input("Wifi Charges: "))
misc = int(input("Miscellaneous Expenses: "))


sum = rent + food + (electricity_units * per_unit_cost) + water + wifi + misc
budget = 20000;


print("Total monthly expense: " + str(sum))

if sum <= budget:
  print("Expenses are within budget.")
else:
  print("Expense are out of budget.")

