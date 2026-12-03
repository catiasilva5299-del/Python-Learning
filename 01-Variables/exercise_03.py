name = input("Please, enter your name: ")
salary = float(input("What's your gross monthly salary?"))
ss_discount = float(input("Enter the Social Security contribution rate (%):"))
irs_discount = float(input("Enter the income tax rate (%):"))
ss_final = salary * (ss_discount/100)
tax_final = salary * (irs_discount/100)
deduction = ss_final + tax_final
net_salary = salary - deduction




print("--- Salary Summary ---")

print(f"Employee:{name}")
print(f"Gross monthly salary:{salary:.2f}€")
print(f"Social Security deduction: {ss_final:.2f}€")
print(f"Income tax deduction: {tax_final:.2f}€")
print(f"Total deduction: {deduction:.2f}€")
print(f"Net monthly salary:{net_salary:.2f}€")
print(f"Net annual salary:{net_salary*14:.2f}€")