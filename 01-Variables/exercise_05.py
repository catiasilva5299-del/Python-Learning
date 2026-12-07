id_name = input("Username: ")
total = 0

for day in range (1,8,1):
     spending = float(input(f"Enter Spending day {day}: "))
     total = total + spending

average = total / 7 

if total <= 50: 
     classification = "Low Spending"

elif total <= 100:
     classification = "Moderate Spending"
else: 
     classification = "High Spending"

print ("---Weekly Report---")
print (f"Username:{id_name} ")
print (f"Total Spending:{total:.2f}€")
print (f"Daily Average: {average:.2f}€")
print (f"Classification: {classification}")
