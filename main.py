"""                                   PYTHON SUPERMARKET SYSTEM (PSS)"""
print("=========================================")
print("*** WELCOME TO PYTHON SUPERMARKET ***")
print("=========================================")
menu = {
    "rice": 150,
    "oil": 180,
    "sugar": 60,
    "tea": 90,
    "milk": 50,
    "flour": 40,
    "salt": 20,
    "soap": 30,
    "shampoo": 120,
    "toothpaste": 80,
    "biscuit": 25,
    "juice": 45,
    "water": 15,
    "eggs": 70,
    "butter": 110,
    "cheese": 130,
    "chocolate": 60,
    "washing powder": 140
}

bill = 0
cart = {}

print("\n--- OUR SPECIAL MENU ---")

for number, (item, price) in enumerate(menu.items(), start=1):
    print(f"{number}. {item.title()}: {price} AFN")

print("-----------------------------------------")

order = input("\n>> Please enter the item you wish to order: ").lower().strip()


if order in menu:
    while True:
        try:
            p_number = int(input(">> How many quantities do you need? : "))

            if p_number > 0:
                break
            else:
                print("Quantity must be greater than zero!")

        except ValueError:
            print("Please enter a valid number!")

    bill += p_number * menu[order]
    cart[order] = cart.get(order , 0) + p_number
else:
    print("--> Sorry, this item is not available in our store!")


while True:
    ex_remarks = input("\n>> Would you like to order anything else? (Y/N): ").lower().strip()
    if ex_remarks == "y":
        ex_order = input(">> Enter the next item name: ").lower().strip()
        
        if ex_order in menu:
            while True:
                try:
                    p_number = int(input(">> How many quantities? : "))

                    if p_number > 0:
                        break
                    else:
                        print("Quantity must be greater than zero!")

                except ValueError:
                    print("Please enter a valid number!")

            bill += p_number * menu[ex_order]
            cart[ex_order] = cart.get(ex_order , 0) + p_number

        else:
            print("--> Sorry, this item is not available in our store!")
    elif ex_remarks == "n":
        break
    else:
        print("--> Invalid Choice! Please enter 'Y' or 'N'.")
print("\n==================================================")
if bill >= 2000:
    discount = bill * 0.10
elif bill >= 1000:
    discount = bill * 0.05
else:
    discount = 0
final_bill = bill - discount
while True:
    try:
        payment = float(input("Enter customer payment: "))

        if payment >= final_bill:
            break
        else:
            print("Insufficient payment! Please enter enough money.")

    except ValueError:
        print("Please enter a valid amount!")

change = payment - final_bill
print("\n================ SHOPPING RECEIPT ================")
print(f"{'Product':<20}{'Qty':<8}{'Price':<10}{'Total'}")
print("-" * 50)

for item, quantity in cart.items():
    price = menu[item]
    total = price * quantity

    print(f"{item.title():<20}{quantity:<8}{price:<10}{total}")

print("-" * 50)

print(f"Subtotal: {bill:.2f} AFN")
print(f"Discount: {discount:.2f} AFN")
print(f"Final Bill: {final_bill:.2f} AFN")
print(f"Payment: {payment:.2f} AFN")
print(f"Change: {change:.2f} AFN")
print("===================================================")
print("Thank you for shopping with us! Have a great day!")
print("===================================================")