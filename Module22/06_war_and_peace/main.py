# TODO здесь писать код
import shutil

def gistograma(_text):
    sorted_letter = {}
    len_text = 0
    for letter in _text:
        if letter.isalpha():
            len_text += 1
            if letter in sorted_letter:
                sorted_letter[letter] += 1
            else:
                sorted_letter[letter] = 1
    for key, value in sorted_letter.items():
        sorted_letter[key] = round(value / len_text, 3)

    return sorted_letter

def main():
    shutil.unpack_archive("voina-i-mir.zip")
    text = open("voyna-i-mir.txt", "r",encoding="UTF-8")
    text_read = text.read()
    gist = gistograma(text_read)
    text.close()
    analys = open("analysis.txt", "w",encoding="UTF-8")
    for key, value in (sorted(gist.items(), key=lambda item: (-item[1], item[0]))):
        analys.write(f"{key} {value}\n")
    # print(json.dumps(sorted(gist.items(), key=lambda item: (-item[1], item[0])),ensure_ascii=False, indent=4))


main()




