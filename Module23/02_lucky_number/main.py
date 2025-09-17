# TODO здесь писать код
import random
# TODO здесь писать код

def main():
    count = 0
    count_list = []
    while count < 777:
        try:
            count_input = int(input("Введите число: "))
            count += count_input
            count_list.append(str(count_input))
            failure = random.randint(1,13)
            if failure == 13:
                print("Вас постигла неудача!")
                break
        except ValueError:
            print("Ошибка: нужно ввести число!")

    with open("out_file.txt", "w+",encoding="UTF-8") as data:
        data.write("\n".join(count_list))
main()

print("Содержимое файла out_file.txt: ")
with open("out_file.txt", "r", encoding="UTF-8") as out_file:
    out_file_read = out_file.read().split("\n")
    for line in out_file_read:
        print(line)