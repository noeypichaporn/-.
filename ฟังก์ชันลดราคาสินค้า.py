def discount_price(price, discount):
    final_price = price - (price * discount / 100)
    return final_price


print(discount_price(1000, 20)) 