#max_of_two(a, b) returns the bigger number (don't use max()).

def max(a,b):
    a = int(input("enter first number: "))
    b = int(input("enter second number: "))

    if(a>b):
        print(f"The number {a} is greater than number {b}")
    else:
        print(f"The number {b} is greater than number {a}")   

max()