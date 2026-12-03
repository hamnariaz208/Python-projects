#1 se 100 tak ke sirf even numbers ka sum nikalo.
total = 0
for i in range (1,101):
    if i % 2 == 0:
        total += i
print(total)        


#short code
print(sum(range(1,101,2)))     #for odd num  
print(sum(range(2,101,2)))     #for even num  