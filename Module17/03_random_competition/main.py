# TODO здесь писать код
import random

first_command = [round(random.uniform(5, 10),2) for _ in range(20)]
print(first_command)
second_command = [round(random.uniform(5, 10),2) for _ in range(20)]
print(second_command)

finish_command = [first_command[idx] if first_command[idx] > second_command[idx] else second_command[idx] for idx in range(len(first_command))]

print(finish_command)