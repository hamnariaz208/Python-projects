# Attendance: Ek list me "P" aur "A" hain, jaise ["P","A","P","P","A"]. Attendance percentage nikalo.
attendence_list = ["P","A","P","P","A"]
total_present = attendence_list.count("P")
total_days = len(attendence_list)
attendence_percentage = (total_present/ total_days) * 100
print(f"Attendance: {attendence_percentage:.0f}%")   