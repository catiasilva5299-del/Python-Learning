customer_name = input("Enter Customer Name: ")
customer_age = int(input("Enter Customer Age: "))

if customer_age <= 0:
    print("Error: Invalid Age")
    exit()
elif customer_age < 18:
    print("Error: UnderAge")
    exit()

driving_license = input("Do you have driver license? (yes/no)").strip().lower()

if driving_license == "yes":
    license = True
elif driving_license == "no": 
    license = False
else: 
    print("Error: Invalid Response")
    exit()

if not license:
    print("Rental Denied: You need a driving license!")
    exit()

license_years = int(input("Enter license years: "))

if license_years < 0:
    print("Error: Invalid years")
    exit()

vehicle_type = input("What's vehicle type? (economy/standard/premium) ").strip().lower()

if vehicle_type == "economy":
    if customer_age >= 18 and license_years >= 1:
        daily_price = 25
    else:
        print("Rental Denied")
        exit()
elif vehicle_type == "standard":
    if customer_age >= 21 and license_years >= 2:
        daily_price = 40
    else: 
        print("Rental Denied")
        exit()
elif vehicle_type == "premium":
    if customer_age >= 25 and license_years >= 5:
        daily_price = 75
    else:
        print("Rental Denied")
        exit()
else :
    print("Error: Invalid Vehicle")
    exit()

rental_days = int(input("Enter rental days: "))

if rental_days < 1:
    print("Invalid Response")
    exit()

aditional_insurance = input("Additional Insurance? (yes/no)").strip().lower()

if aditional_insurance == "yes":
    insurance = True 
elif aditional_insurance == "no":
    insurance = False
else: 
    print("Error: Invalid Response")
    exit()

if insurance == True:
    insurance_cost = rental_days * 15
elif insurance == False:
    insurance_cost = 0

if rental_days >= 14:
    discount = 20
elif rental_days >= 7:
    discount = 10
else:
    discount = 0

rental_cost = (daily_price * rental_days) 
discount_amount = (rental_cost * discount) / 100
final_amount = (rental_cost - discount_amount) + insurance_cost

print("-----Rental Report-----")
print(f"Customer: {customer_name}")
print(f"Age: {customer_age}")
print (f"License: {license}")
print(f"Vehicle: {vehicle_type}")
print(f"Rental Days: {rental_days}")
print(f"Daily Price: {daily_price:.2f}€")
print(f"Rental Cost: {rental_cost:.2f}€")
print(f"Discount: {discount}%")
print(f"Discount Amount: {discount_amount:.2f}€")
print(f"Insurance Cost: {insurance_cost:.2f}€")
print(f"Final Amount: {final_amount:.2f}€")
print("Rental Approved!")