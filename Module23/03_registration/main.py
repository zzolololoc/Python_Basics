
# TODO здесь писать код

def sorted_people(people_list):
    _registrations_good = []
    _registrations_bad = []

    for idx, arguments in enumerate(people_list, start=1):
        try:
            if not len(arguments) == 3:
                _registrations_bad.append(f"{idx}) {''.join(arguments)} \t\tНЕ присутствуют все три поля:")
                raise IndexError
            name, mail, age = arguments
            if not name.isalpha():
                _registrations_bad.append(f"{idx}) {name} {mail} {age} \t\tПоле «Имя» содержит НЕ только буквы")
                raise NameError
            elif not "@" and "." in mail:
                _registrations_bad.append(f"{idx}) {name} {mail} {age} \t\tПоле «Имейл» НЕ содержит @ и . (точку):")
                raise SyntaxError
            elif not 10 < int(age) < 99:
                _registrations_bad.append(f"{idx}) {name} {mail} {age} \t\tПоле «Возраст» НЕ является числом от 10 до 99")
                raise ValueError
            else:
                _registrations_good.append(f"{name} {mail} {age}")
        except IndexError:
            pass
        except NameError:
            pass
        except SyntaxError:
            pass
        except ValueError:
            pass
    return _registrations_good, _registrations_bad


def main():
    try:
        with open("registrations.txt", "r", encoding="UTF-8") as data:
            data_list = data.read().split("\n")
            info_people_list = []
            for i in data_list:
                info_people_list.append(i.split())
        registrations_good, registrations_bad = sorted_people(info_people_list)
        with open("registrations_good.log", "w+", encoding="UTF-8") as good_log:
            for i in registrations_good:
                good_log.write(f"{i}\n")
        with open("registrations_bad.log", "w+", encoding="UTF-8") as bad_log:
            for i in registrations_bad:
                bad_log.write(f"{i}\n")
    except FileNotFoundError:
        print("Ошибка: Отсутствует registrations.txt")

main()