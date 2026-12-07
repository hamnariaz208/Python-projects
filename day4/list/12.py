# 10. Expense tracker: Ek mahine ke daily kharche list me hain. Batao kis din sabse zyada kharcha hua, aur kitne din kharcha average se zyada tha.
expenses = [
    250, 400, 150, 800, 300, 120, 500,
    650, 200, 350, 100, 900, 450, 275,
    180, 600, 320, 220, 700, 150, 380,
    260, 1000, 140, 480, 330, 210, 560,
    190, 420
]
avg = sum(expenses)/len(expenses)
highest_expense = max(expenses)
highest_day = expenses.index(highest_expense) + 1
expense_result = []
for expense in expenses:
    if expense > avg:
        expense_result.append(expense)
print(f"Average kharcha: {avg:.2f}")
print(f"Sabse zyada kharcha: {highest_expense} (din {highest_day})")
print(f"Average se zyada kharche wale din: {len(expense_result)}")       