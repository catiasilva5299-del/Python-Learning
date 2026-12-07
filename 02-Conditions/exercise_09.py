name = input("Enter customer name: ")
age = int(input("Enter customer age: "))

if age <= 0:
     print("Error: Invalid Age.")
     exit ()
elif age < 16:
     print("Error: UnderAge, access denied")
     exit()


membership = input("Do you have an active membership? (yes/no): ") .lower().strip()

if membership == "yes":
    active = True
elif membership == "no":
     active = False
else:
    print("Error: Invalid response")
    exit()

daily_pass = input("Do you have a daily pass?(yes/no):").lower().strip()

if daily_pass == "yes":
     daily = True
elif daily_pass == "no":
     daily = False
else:
    print("Error: Invalid Response")
    exit()


suspension = input("Are you suspended? (yes/no):") .lower().strip()

     
if suspension == "yes":
     sus = True
elif suspension == "no":
     sus = False
else:
     print("Error: Invalid Response")
     exit()

if sus:
     condition ="Error: You are suspended. Access is prohibited!"
elif active == True or daily == True:
     condition = "Access granted"
elif not active and not daily:
     condition = "Access Denied"


print("-----Gym Access Report-----")
print(f"Customer:{name}")
print(f"Customer Age: {age}")
print(f"Active Membership: {active}")
print (f"Daily Pass: {daily}")
print(f"Suspended: {sus}")
print (f"Access Status: {condition}")