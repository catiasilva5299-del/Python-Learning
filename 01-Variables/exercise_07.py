company_name = input("Insert the company's name: ")
employee = int(input("How many employees does the company have? "))
total = 0 
low= 0
medium = 0
high = 0


for i in range (1, employee +1):
    salary = float(input(f"What is the monthly salary of employee {i}: " ))
    total = total + salary


    if salary < 1000: 
        low = low + 1
    elif salary <= 2000:
        medium = medium + 1
    else: 
        high = high + 1


    annual_salary = salary * 12
    print(f"Annual salary: {annual_salary:.2f} €")

salary_average = total / employee

print("----Final Report----")
print (f"Company Name: {company_name}")
print (f"Employee Number: {employee}")
print (f"Salary Total: {total:.2f}€")
print (f"Salary Average: {salary_average:.2f}€")
print (f"Employee with low salary: {low}")
print (f"Employee with the medium salary : {medium}")
print (f"Employee with the high salary: {high}")