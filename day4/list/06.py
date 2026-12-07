# Temperature: Ek hafte ka temperature list me hai. Sabse garam aur sabse thanda din (index) batao.
temp = [32, 35, 29, 38, 31, 27, 34]

hotest = max(temp)
coldest = min(temp)
print(f"the hotest temperature of the day is: {temp.index(hotest)}")
print(f"the coldest temperature of the day is: {temp.index(coldest)}")
