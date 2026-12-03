#User se ek number lo aur uske digits ka sum nikalo (e.g. 1234 → 10).


num = input(("Enter a number: "))
total = 0
while(num > 0):
       digit = num % 10      # last digit nikalo
       total += digit        # total mein add karo
       num = num // 10       # last digit hata do

print("Sum of digits:", total)