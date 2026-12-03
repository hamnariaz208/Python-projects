#1 se 50 tak numbers print karo, lekin:
# 3 ka multiple ho to number ki jagah Fizz
# 5 ka multiple ho to Buzz
# dono ka multiple ho to FizzBuzz

for i in range(1, 51):
    if(i%3 == 0):
        print("fizz")
    elif(i%5 ==0):
        print("Buzz")
    elif(i%3 == 0 or i%5 == 0):
        print("FizzBuzz")
    else:
        print(i)            