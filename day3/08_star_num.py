#stats(numbers) returns the min, max, and average together (multiple return values).



def stats(numbers,round_to= 2):
    avg = round(sum(numbers)/len(numbers), round_to)
    return min(numbers), max(numbers),avg

print(stats([2,3,4,6,8]))