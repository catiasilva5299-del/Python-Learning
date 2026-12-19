name = input("Insert your name: ")
age = int(input("Insert your age:"))

if age < 0:
    print("Error: Invalid Age")
    exit()
elif age < 18:
    print("Loan Denied: UnderAge")
    exit()


employment = input("Do you have employment agreement?(yes/no)").strip().lower()

if employment == "yes":
    employment_contract = True
elif employment == "no":
    print("Loan denied: Unemployed")
    exit()
else:
    print("Error: Invalid Response")
    exit()

monthly_salary = float(input("Enter your monthly salary: "))

employment_years = int(input("Employement years: "))

if monthly_salary <= 0 or employment_years <0:
    print("Invalid Values")
    exit()


debt = input("Do you have any debts)(yes/no)").strip().lower()

if debt == "yes":
    print("Loan Denied: Has debts")
    exit()
elif debt == "no":
    debts = False
else:
    print("Invalid Response")
    exit()

loan_type = input("Insert Loan Type)(car/personal/housing)").strip().lower()
loan_duration = int(input("Insert loan duration"))
loan_amount = float(input("Insert loan amount: "))


if loan_duration <= 0 or loan_amount <= 0:
    print("Error: Invalid Values")
    exit()

if loan_type == "car":
    if age < 21:
        print("Loan Denied")
        exit()
    if monthly_salary < 1000:
            print("Loan Denied")
            exit()
    if employment_years < 2:
            print("Loan Denied")
            exit()
    if loan_amount > 35000:
            print("Loan Denied")
            exit()
    if loan_duration > 8:
            print("loan denied")
            exit()
    interest = 6

elif loan_type == "housing":
    if age < 25:
          print("loan denied")
          exit()
    if monthly_salary < 1500:
          print("loan denied")
          exit()
    if employment_years < 3: 
         print("loan denied") 
         exit()
    if loan_amount > 250000:
        print("loan denied")
        exit()
    if loan_duration > 30:
         print ("Loan Denied")
         exit()
    interest = 4

elif loan_type == "personal":
     if age < 18:
          print ("loan denied")
          exit()
     if monthly_salary < 850:
          print("Loan Denied")
          exit()
     if employment_years < 1:
          print("Loan Denied")
          exit()
     if loan_amount > 100000:
         print("Loan Denied")
         exit()
     if loan_duration > 5:
          print("Loan Denied")
          exit()
     interest = 8

else: 
     print("Error: Loan Denied")
     exit()


total_interest = (loan_amount * interest * loan_duration)/100
total_repayment = loan_amount + total_interest
monthly_payment = total_repayment / (loan_duration*12)
maximum_payment = monthly_salary * 0.35

if monthly_payment > maximum_payment:
     print("Payment to High")
     exit()
else:
     loan_status = ("Approved")

print (f"===== {loan_status} =====")
print (f"Customer: {name}")
print (f"Loan Type: {loan_type}")
print (f"Loan Amount: {loan_amount}€")
print (f"Loan Duraction: {loan_duration}")
print (f"Interest Rate: {interest}%")
print (f"Total Interest: {total_interest:.2f}€")
print (f"Total Repayment: {total_repayment:.2f}€")
print (f"Monthly Payment: {monthly_payment:.2f}€")