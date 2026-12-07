# 6. Duplicate email: Ek list me emails hain, kuch repeat hote hain. Unique emails ki list banao (order same rakhte hue).
emails = [
    "ali@gmail.com",
    "sara@yahoo.com",
    "ali@gmail.com",
    "ahmed@gmail.com",
    "sara@yahoo.com",
    "zain@outlook.com",
    "ahmed@gmail.com"
]
unique_mails = []
for email in emails:
    if email not in unique_mails:
        unique_mails.append(email)
print(unique_mails)        