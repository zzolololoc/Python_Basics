# TODO здесь писать код

class Student:

    def __init__(self, s_n, number_group, progress):
        self.s_n = s_n
        self.number_group = number_group
        self.progress = progress
        self.gpa = sum(progress) / len(progress)

    def info(self):
        print(f"ФИ: {self.s_n}"
              f"\nНомер группы: {self.number_group}"
              f"\nУспеваемость: {self.progress}"
              f"\nСредний балл: {self.gpa}")

students = [["Костя Потапов", 1, [50,50,50,50,50]], ["Паша Техник", 2, [15,15,15,15,15]], ["Богдан Чернов", 3, [99,99,99,99,99]],
           [ "Кирилл Кладов", 4, [20,20,20,20,20]], ["Денис Быркин", 5, [45,45,45,45,45]], ["Настя Савинкова", 6, [32,32,32,32,32]],
           [ "Людмила Зарченко", 7, [53,53,53,53,53]],["Вероника Демченко", 8, [25,25,25,25,25]],
            ["Юля Саяпина", 9, [75,75,75,75,75]], ["Наташа Уваровская", 10, [60,60,60,60,60]]]

student_objects = []

for i_student in students:
    name, number_group, progress = i_student
    student = Student(name, number_group, progress)
    student_objects.append([student, student.gpa])

for i in sorted(student_objects, key=lambda gpa: gpa[1], reverse=True):
    i[0].info()

