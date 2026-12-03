#User se ek number lo aur batao ke wo positive, negative ya zero hai.


num = int(input("Enter a number: "))
if(num < 0):
    print(f"The number: {num} is Negative -ve")
elif(num>0):
    print(f"The number: {num} is positive +ve")
else:
    print(f"The number: {num} is zero")        