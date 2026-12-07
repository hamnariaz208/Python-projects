# Database Rows:
# Rows come back as tuples like ("Ahmed", "Lahore", 25). 
# Convert a list of such rows into a list of dictionaries using the column names ("name", "city", "age").
column =  ("name", "city", "age")
rows = [
    ("Ahmed", "Lahore", 25),
    ("Sara", "Karachi", 22),
    ("Zain", "Multan", 30),
]
result =  []
for row in rows:
    person = {}
    person["name"] = row[0]
    person["city"] = row[1]
    person["age"] = row[2]
    result.append(person)
print(person)    