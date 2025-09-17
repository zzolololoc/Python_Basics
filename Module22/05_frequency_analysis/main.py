# TODO здесь писать код
import json
from os import write


def gistograma(_text, eng_alpha):
    sorted_letter = {}
    len_text = 0
    for letter in _text:
        if letter in eng_alpha:
            len_text += 1
            print(letter)
            if letter in sorted_letter:
                sorted_letter[letter] += 1
            else:
                sorted_letter[letter] = 1
    for key, value in sorted_letter.items():
        sorted_letter[key] = round(value / len_text, 3)

    return sorted_letter


def main():
    text = open("text.txt", "r")
    english_alphabet = list("abcdefghijklmnopqrstuvwxyz")
    text_read = text.read().lower()
    gist = gistograma(text_read, english_alphabet)
    text.close()
    analys = open("analysis.txt", "w")
    for key, value in (sorted(gist.items(), key=lambda item: (-item[1], item[0]))):
        analys.write(f"{key} {value}\n")
    # print(json.dumps(sorted(gist.items(), key=lambda item: (-item[1], item[0])),ensure_ascii=False, indent=4))


main()


