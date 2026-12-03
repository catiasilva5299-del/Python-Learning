product_name = input("Please enter the product name: ")
product_price = float(input("Please enter the product price: "))
quantity = int(input("Please enter the quantity: "))
discount = float(input("Please enter the discount percentage: "))

total_price = product_price * quantity
discount_amount = total_price * (discount / 100)
final_price = total_price - discount_amount

print("---- Product Information ---")
print(f"Product Name: {product_name}")
print(f"Product Price: €{product_price:.2f}")   
print(f"Quantity: {quantity}")
print(f"Discount: {discount}%")
print(f"Total Price: €{total_price:.2f}")
print(f"Discount Amount: €{discount_amount:.2f}")
print(f"Final Price: €{final_price:.2f}")
print ("Thank you for your purchase!")
