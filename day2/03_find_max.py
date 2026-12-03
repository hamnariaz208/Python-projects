#Teen numbers lo aur unmein se sabse bara number print karo (bina max() use kiye).

a = int(input("Enter First number: "))
b = int(input("Enter Second number: "))
c = int(input("Enter Third number: "))
if a>b and a>c:
    print(f"The number {a} is Greatest")
elif b>c and b>a:
    print(f"The number {b} is Greatest")
else:
    print(f"The number {c} is Greatest")    