# #room rent
# food price
# electricity bill
# water bill
# rent
# charges of per unit electricity
# person
 
rent = int(input("Enter the rent amount: "))
food_price = int(input("Enter the food price: "))
electricity_bill = int(input("Enter the electricity bill amount: "))
water_bill = int(input("Enter the water bill amount: "))
electricity_charges = int(input("Enter the charges per unit of electricity: "))
charges_per_unit = int(input("Enter the number of units consumed: "))
person = int(input("Enter the number of persons: "))

output = (rent + food_price + electricity_bill + water_bill + (electricity_charges * charges_per_unit)) / person
print("Each person has to pay:", output)
