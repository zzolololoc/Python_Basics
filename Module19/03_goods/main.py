import json
from itertools import product

goods = {
    'Лампа': '12345',
    'Стол': '23456',
    'Диван': '34567',
    'Стул': '45678',
}

store = {
    '12345': [
        {'quantity': 27, 'price': 42},
    ],
    '23456': [
        {'quantity': 22, 'price': 510},
        {'quantity': 32, 'price': 520},
    ],
    '34567': [
        {'quantity': 2, 'price': 1200},
        {'quantity': 1, 'price': 1150},
    ],
    '45678': [
        {'quantity': 50, 'price': 100},
        {'quantity': 12, 'price': 95},
        {'quantity': 43, 'price': 97},
    ],
}

# TODO здесь писать код

#
def cost_calculation():
    total_price = dict()
    for key,value in goods.items():
        total_summ = 0
        total_quantity = 0
        product = store[goods[key]]
        for products in product:
            quantity = products["quantity"]
            price = products["price"]
            total_summ += quantity * price
            total_quantity += quantity

        total_price[key] = {"name": key, "count": total_quantity, "total_cost": total_summ}
    return total_price


total_price = cost_calculation()

# Удобный принт через json
print(json.dumps(total_price, ensure_ascii=False,indent=4))

