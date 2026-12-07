name = input("Enter customer name: ")
total_sale = float(input("Enter purchase amount: "))

if total_sale <= 0:
    print ("Error: Invalid Amount")
    exit()

membership = input("Are you member? (yes/no) ").strip() .lower() 

if membership == "yes" and total_sale < 50:
    discount = 5
elif membership == "no" and total_sale < 50:
    discount = 0
elif membership == "yes" and total_sale < 100:
    discount = 10
elif membership == "no" and total_sale < 100:
    discount = 5
elif membership == "yes" and total_sale >= 100:
    discount = 20
elif membership == "no" and total_sale >= 100:
    discount= 10
else:
    print("Error: Invalid membership response")
    exit()



discount_value= (total_sale * discount) / 100
final_amount= total_sale- discount_value

print("-----Purchase Report-----")

print(f"Customer: {name}")
print(f"Purchase amount: {total_sale:.2f}€")
print(f"Discount Percentage: {discount}%")
print(f"Discount Amount: {discount_value:.2f}€")
print(f"Final amount: {final_amount:.2f}€")