#Find the second largest number in a list without sorting it.

# list = [2,3,6,4,7]
# biggest = max(list)
# list.remove(biggest)
# answer= max(list)
# print(answer)

def second_largest(marks):
    biggest = max(marks)
    marks.remove(biggest)
    return max(marks)
print(second_largest([23,76,32,765]))