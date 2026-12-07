# 7. Waiting list: Ek queue list me naam hain. Pehla banda hatao (jiska kaam ho gaya), aur naya banda end me jodo.
waiting_list = ["hamna", "farwa", "marwa", "ayman", "meerab", "mubshra"]
done = waiting_list.pop(0)
print(f"{done} ka kaam ho gaya")
waiting_list.append("armish")
print(waiting_list)