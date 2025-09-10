# TODO здесь писать код




def zipping(_string, _motorcade):
    return ((string[i], motorcade[i]) for i in range(len(string)))


string = "abcd"
motorcade = (10, 20, 30, 40)


zip_string_motorcade = zipping(string, motorcade)


print(zip_string_motorcade)

for i in zip_string_motorcade:
    print(f"{i}")