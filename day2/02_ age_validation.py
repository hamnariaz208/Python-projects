#User se age lo aur batao: 0-12 "Child", 13-19 "Teenager", 20-59 "Adult", 60+ "Senior".
age = int(input("Enter a age: "))
if(age <= 12):
    print("you're child")
elif(age >= 13 and age <= 19):
    print("You're Teenager")
elif(age >= 20 and age <= 59):
    print("You're Adult")
else:
    print("you're senior")       