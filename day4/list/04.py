#Marks ka average: Ek student ke 5 subjects ke marks list me hain. Average nikalo, 
# aur batao kitne subjects me marks average se zyada hain.
student = [87,56,78,92,66]

avg = sum(student)/ len(student)
result = []

for marks in student:
    if marks > avg :
        result.append(marks)
print(f"The average of the marks is: {avg}")
print(f"Marks above average: {result}")
print(f"Number of subjects above average: {len(result)}")       