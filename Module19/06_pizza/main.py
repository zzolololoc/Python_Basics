# TODO здесь писать код

count_order = int(input("введите кол-во заказов: "))
orders_dict = dict()
for i in range(count_order):
    order = input(f"{i + 1} заказ: ").capitalize().split()
    if order[0] in orders_dict.keys():
        if order[1] not in orders_dict[order[0]]:
            orders_dict[order[0]][order[1]] = int(order[2])
        else:
            orders_dict[order[0]][order[1]] += order[2]
    elif order[0] not in orders_dict.keys():
        orders_dict[order[0]] = {order[1]:order[2]}


for key,values in orders_dict.items():
    print(f"{key}:")
    for _k,_v in values.items():
        print(f"\t\t{_k.capitalize()}: {_v}")




