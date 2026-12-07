# RGB to Hex: Colors are stored as tuples like (255, 128, 0). 
# Write a function that converts an RGB tuple to a hex string like #FF8000.

colors = (255, 128, 0)
def RGB_Hex(rgb):
    r,g,b = rgb
    return f"#{r:02X}{g:02X}{b:02X}"
print(RGB_Hex(colors))



