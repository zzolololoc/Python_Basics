
# TODO здесь писать код

def check_message():
    try:
        with open("message.txt", "r+", encoding="UTF-8") as message:
            message_txt = message.read()
            print(message_txt)
    except FileNotFoundError:
        print("Чат пустой")


def write_chat(_user):
    text_uesr = input("Введите сообщение: ")
    try:
        with open("message.txt", "a+", encoding="UTF-8") as message:
            message.write(f"{_user}: {text_uesr}\n")
    except FileNotFoundError:
        with open("message.txt", "w+", encoding="UTF-8") as message:
            message.write(f"{_user}: {text_uesr}\n")


def main():
    while True:
        user = input("Введите имя пользователя: ")
        answer = int(input("1 - Посмотреть текущий текст чата."
                           "\n2 - Отправить сообщение (затем вводит сообщение)."
                           "\n"))
        if answer == 1:
            check_message()
        elif answer == 2:
            write_chat(user)


main()