shop = [
        ['каретка', 1200],
        ['шатун', 1000],
        ['седло', 300],
        ['педаль', 100],
        ['седло', 1500],
        ['рама', 12000],
        ['обод', 2000],
        ['шатун', 200],
        ['седло', 2700]
]


# TODO здесь писать код


def find_details():
    detail = input("Введите название детали: ").lower()
    selected_product = []
    for idx, product in enumerate(shop):
        name, cost = product
        if name == detail:
            selected_product.append(product)
    print(f"Кол-во деталей: {len(selected_product)}")

    return selected_product


def count(selected_product):
    total_sum = 0
    for name, cost in selected_product:
        total_sum += cost
    print(f"Общая стоимость: {total_sum}")

    return total_sum


selected_products = find_details()
print(count(selected_products))