def calculate_discount(price, discount_percent):
    if price < 0 or discount_percent < 0:
        return 0
    if discount_percent > 100
        return 0

    discount = price * (discount_percent / 100)
    final_price = price - discount
    return round(final_price, 2)


print(calculate_discount(100, 15))