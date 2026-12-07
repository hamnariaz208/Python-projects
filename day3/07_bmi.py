#bmi(weight, height, round_to=1) returns BMI rounded to round_to decimals.

def bmi(weight, height, round_to=1):
    return round(weight / height ** 2, round_to)
weight = float(input("enter your weight: "))
height = float(input("enter your height: "))

print(bmi(weight, height))