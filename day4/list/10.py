# 8. Price discount: Prices ki list lo aur har price pe 25% discount lagake nayi list banao.
prices = [2500, 2200, 4000, 10000, 8000, 5000]
discounted = []
#Nayi price = price − (price × 25 / 100)
for price in prices:
    new_price = int(price - ((price * 25) / 100))
    discounted.append(new_price)
print(discounted)    