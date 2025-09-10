players = {
    ("Ivan", "Volkin"): (10, 5, 13),
    ("Bob", "Robbin"): (7, 5, 14),
    ("Rob", "Bobbin"): (12, 8, 2)
}

# TODO здесь писать код

# Через апенды и временный список
# def my_tuple(data):
#     merged_data = []
#     for key, value in data.items():
#         temp = []
#         for name in key:
#             temp.append(name)
#         for score in value:
#             temp.append(score)
#         merged_data.append(tuple(temp))
#     return merged_data


# через складывание кортежей (что более быстро и лаконично)
# def my_tuple(data):
#     merged_data = []
#     for key, value in data.items():
#         merged_data.append(key + value)
#     return merged_data



print(my_tuple(players))