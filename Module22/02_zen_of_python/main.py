# TODO здесь писать код


def get_lines():
    zen = open("zen.txt", "r")
    data = zen.read().split("\n")
    _zen_list = []
    for i_zen in data:
        _zen_list.append(i_zen)
    return _zen_list


def main():
    zen_list = get_lines()
    zen_list.reverse()
    for j in zen_list:
        print(j)


main()


