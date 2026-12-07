#Shopping Cart: A cart is a list of (item, price, quantity) tuples.
#Calculate the total bill and print each line as item: price x qty = subtotal.
cart_list = [
    ("ice_cream", 600, 2),
    ("cold_drink", 200, 4 ),
    ("burger", 800, 3) 
    ]
total = 0
for item, price, quantity in cart_list:
    subtotal = price*quantity
    total += subtotal
    print(f"{item}: {price} x {quantity} = {subtotal}")
print("Total bill:", total)   