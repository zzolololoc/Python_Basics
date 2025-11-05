# TODO здесь писать код
import json
import re
from deepdiff import DeepDiff


def json_to_dict(json_file):
    with open(json_file, "r", encoding="UTF-8") as _json_file:
        json_data = json.load(_json_file)
        return json_data


def search_key(json_data, target_key):
    temp_data = {}
    for key, value in json_data.items():
        if key == target_key:
            temp_data[key] = value
        if isinstance(value, dict):
            temp_data.update(search_key(value, target_key))
    return temp_data


def main():
    diff_list = ["services", "staff", "datetime"]


    json_old = json_to_dict("json_old.json")
    json_new = json_to_dict("json_new.json")
    result = {}


    for key in diff_list:
        first_key = search_key(json_old, key)
        second_key = search_key(json_new, key)
        if key in first_key and key in second_key and first_key[key] != second_key[key]:
            temp_dict = {
                key: {
                    "old_value": first_key[key],
                    "new_value": second_key[key]
                }
            }

            result.update(temp_dict)


    print(json.dumps(result, indent=4, ensure_ascii=False))


if __name__ == "__main__":
    main()

# Решение через библиотеку diff (очень удобно изначально решил так но подумал что вы не примите)
# json_old_find = []
# json_new_find = []


# for i in diff_list:
#     result_old = (search_key(json_old, i))
#     json_old_find.append(result_old)
#     result_new = (search_key(json_new, i))
#     json_new_find.append(result_new)


# diff = DeepDiff(json_old_find, json_new_find, ignore_order=True)
# print(diff)

