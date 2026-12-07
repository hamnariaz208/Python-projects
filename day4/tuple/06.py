# Bank Transactions:
# Transactions are (date, type, amount) where type is "deposit" or "withdraw". 
# Calculate the final balance and find the largest withdrawal.

transactions = [
    ("2026-12-01", "deposit", 5000),
    ("2026-12-02", "withdraw", 1200),
    ("2026-12-03", "deposit", 3000),
    ("2026-12-04", "withdraw", 2500),
    ("2026-12-05", "withdraw", 800),
]
balance = 0
largest_withdrawal = 0
for date,type, amount in transactions:
    if type == "deposit":
        balance += amount
    else:
        balance -= amount
        if amount > largest_withdrawal:
            largest_withdrawal = amount
print("Final balance:", balance)
print("Largest withdrawal:", largest_withdrawal)                 
