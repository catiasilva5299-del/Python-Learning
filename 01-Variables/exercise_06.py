name = input("Insert your Student Name: ")
subjects = int(input("How many subjects do you have? "))
total = 0
passed = 0 
failed = 0 


for i in range (1, subjects + 1):
    grade = float(input(f"Enter grade for subject {i}: "))
    total = total + grade

    if grade >= 10:
        passed = passed + 1
    else: 
        failed = failed + 1 

average =  total / subjects

if average >= 18:
    classification = "Excellent!"
elif average >= 14: 
    classification = "Good!"
elif average >= 10: 
    classification= "Sufficient!"
else: 
    classification= "Insufficient!"

print("-----Student Report-----")
print(f"Student: {name} ")
print (f"Total Subjects: {subjects}")
print (f"Total Grades: {total}")
print (f"Average grade: {average:.2f}")
print (f"Passed subjects: {passed}")
print (f"Failed Subjects: {failed}")
print (f"Classification: {classification}")