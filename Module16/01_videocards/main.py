# TODO здесь писать код

videocards = []


quanity_videocards = int(input("Введите кол-во видеокарт: "))

for position in range(quanity_videocards):
    videocards_input = int(input(f"видеокарта {position + 1}: "))
    videocards.append(videocards_input)

videocards_copy = videocards.copy()

for vidocard in videocards:
    if vidocard == max(videocards):
        videocards_copy.remove(vidocard)

print(f"новый спсисок видеокарт: {videocards_copy}")


