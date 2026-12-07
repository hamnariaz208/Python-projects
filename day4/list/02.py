
#Remove duplicates from a numbers while keeping the original order.
numbers = [1,2,6,5,9,6,2,4,9,3,2]
result = []
for n in numbers:
    if n not in result:
        result.append(n)

print(result)