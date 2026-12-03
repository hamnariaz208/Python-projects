#Ek number lo aur check karo wo prime hai ya nahi (hint: 2 se n-1 tak loop chalao, aur break use karo).
num = int(input("Enter a number: "))
if num < 2 :
    print("not prime")
else:    
    for i in range(2, num):
        if(num % i == 0):
            print("not prime")
            break
    else:
            print("Prime")       