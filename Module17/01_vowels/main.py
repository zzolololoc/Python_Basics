# TODO здесь писать код
vowels_list = ["а", "я", "о", "ё", "у", "ю", "ы", "э", "и", "е"]
text = input("Введите текст: ")

#по старой привычке :)
# for i in text_list:
#     for j in vowels_list:
#         if i.lower() == j.lower():
#             vowels_count.append(i)
#это уже рабочий код!
vowels_count = [dildo for dildo in text for j in vowels_list if dildo.lower() == j.lower()]
print(f"Список гласных букв {vowels_count}"
      f"\nДлина списка {len(vowels_count)}")