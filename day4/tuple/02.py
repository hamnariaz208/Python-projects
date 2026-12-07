# Student Records: Store each student as (roll_no, name, marks). From a list of 10 students, print the topper's name and the class average.
students = [
    (1, "Ali", 85),
    (2, "Sara", 92),
    (3, "Zain", 78),
    (4, "Ayesha", 88),
    (5, "Bilal", 67),
    (6, "Fatima", 95),
    (7, "Usman", 73),
    (8, "Noor", 81),
    (9, "Hassan", 59),
    (23, "Hamna", 98),
]
highest_marks = max(students, key=lambda s:s[2])
avg = sum(s[2] for s in students)/len(students)
print(f"The topper of the class is {highest_marks[1]} with marks {highest_marks[2]}")
print(f"The average of the class is {avg:.2f} ")