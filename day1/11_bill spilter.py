bill = int(input("Enter bill: "))
tip_percent = float(input("Enter a tip percentage: "))
people = int(input("Enter total people: "))
tip_amount = bill * tip_percent / 100
total      = bill + tip_amount
per_person = total / people


print(f"Tip amount: {tip_amount}")
print(f"Total bill with tip: {total}")
print(f"Each person pays: {per_person:.2f}")