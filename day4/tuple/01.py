# GPS Distance: Locations are stored as (latitude, longitude). Given home = (29.40, 73.25) and office = (29.45, 73.30), write a function that returns the straight-line distance between them

import math

def distance(p1, p2):
    lat1, lon1 = p1
    lat2, lon2 = p2
    return math.sqrt((lat2 - lat1) ** 2 + (lon2 - lon1) ** 2)

home = (29.40, 73.25)
office = (29.45, 73.30)

print(distance(home, office))