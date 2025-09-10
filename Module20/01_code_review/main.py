import json

students = {
    1: {
        'name': 'Bob',
        'surname': 'Vazovski',
        'age': 23,
        'interests': ['biology, swimming']
    },
    2: {
        'name': 'Rob',
        'surname': 'Stepanov',
        'age': 24,
        'interests': ['math', 'computer games', 'running']
    },
    3: {
        'name': 'Alexander',
        'surname': 'Krug',
        'age': 22,
        'interests': ['languages', 'health food']
    }
}


def sort_student(dict):
    lst = []
    string = ''
    pairs = []
    for key in dict:
        lst += (dict[key]['interests'])
        string += dict[key]['surname']
        pairs.append((key, students[key]['age']))
    return lst, len(string), pairs


my_lst, total_l_surname, pairs = sort_student(students)


print(f'Список пар "ID студента — возраст": {pairs}')
print(f"Полный список интересов всех студентов: {my_lst}")
print(f"Общая длина всех фамилий студентов: {total_l_surname}")

# TODO исправить код
