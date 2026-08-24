def discount_price(price, discount):
    return price - (price * discount / 300)

print(discount_price(1000, 10))  