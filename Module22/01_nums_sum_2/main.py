# TODO здесь писать код
import os

def search_int(nums):
    total_num = 0
    for i_nums in nums:
        nums_list = i_nums.split()
        for i_elem in nums_list:
            if i_elem.isdigit():
                total_num += int(i_elem)
    return total_num


numbers = open('numbers.txt', "r", encoding="UTF=8")
print(f"Содержимое файла numbers.txt"
      f"\n{numbers.read()}")
numbers.seek(0)
total_nums = search_int(numbers)


numbers.close()


answer = open("answer.txt", "w+", encoding="UTF=8")
answer.write(str(total_nums))
answer.seek(0)
print(f"Содержимое файла answer.txt"
      f"\n{answer.read()}")
answer.close()
