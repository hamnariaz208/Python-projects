#User se ek string lo aur batao usmein kitne vowels (a, e, i, o, u) hain.

text = input("enter something here: ")

print(sum(ch in "aeiou" for ch in text.lower()))