amount = float(input("Enter the amount of your total purchase: "))

if amount >= 50000:
    discount = amount * 0.20
    print("You got 20% discount")
elif amount >= 49999:
    discount = amount * 0.10
    print("You got 10% discount")
elif amount >= 29999:
    discount = amount * 0.05
    print("You got 5% discount")
else:
    print("No discount")

delivery = input("Do you want your items to be  delivered?(Yes/No): ")
if delivery == "Yes":
    delivery_fee = 1500
    print(f"You will pay a delivery fee of #{delivery_fee}")
elif delivery == "No":
    delivery_fee = 0

final_amount = amount - discount + delivery_fee
print(f"Total purchase: #{amount}")
print(f"Discount: #{discount}")
print(f"Delivery fee: #{delivery_fee}")
print(f"Your total purchase amount is: #{final_amount}")







