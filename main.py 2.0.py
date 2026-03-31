# Task D1 — Multiple Orders(while loop)
customer_name = str(input("Enter customer name: "))
subtotal = 0
count = 0

while True:
    name_of_item = str(input("Enter item name (or 'done' to finish): "))
    if name_of_item == "done":
        break
    
    price = float(input("Enter price: "))
    subtotal += price
    count += 1

print()
print("Customer :", customer_name.upper())
print("Items :", count)
print("Subtotal :", float(subtotal), "KZT")
print()
print()

#Task D2 — Time-Based Discount (if/elif/else)
current_hour = int(input("Enter current hour (0-23): "))

if 6<= current_hour < 12:
    discount = subtotal * 0.10
    save_as = 'Morning discount'

elif 12<= current_hour < 17:
    discount = 0
    save_as = 'No discount'

elif 17<= current_hour < 22:
    discount = subtotal * 0.05
    save_as = 'Evening discount'

else:
    print("Closed")
print()
temporary_total = subtotal - discount
tip = temporary_total * 0.10
total = temporary_total + tip

print("-" * 30)
print("Time period : ", save_as)
print("Discount : ", float(discount), "KZT")
print("Tip (10%) : ", float(tip), "KZT")
print("Total : ", float(total), "KZT")
print("-" * 30)
print()
print()

#Task D3 — Name Analysis (strings)
print("Name uppercase : ", customer_name.upper())
print("Name lowercase : ", customer_name.lower())
print("Name length : ", len(customer_name))
if customer_name[0].upper() == 'A' or customer_name[0].upper() == 'S':
    print("VIP customer")
else:
    print("Regular customer")
