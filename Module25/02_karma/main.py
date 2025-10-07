# TODO здесь писать код
import random


class KillError(Exception):
   pass

class DrunkError(Exception):
   pass

class CarCrashError(Exception):
   pass

class GluttonyError(Exception):
   pass

class DepressionError(Exception):
   pass


def one_day():
   error_list = [KillError, DrunkError, CarCrashError, GluttonyError, DepressionError]
   karm_count = random.randint(1, 7)
   error = random.randint(1, 10)
   if error == 10:
      error_type = random.choice(error_list)
      raise error_type()
   return karm_count


def main():
   karma = 0
   with open("karma.log", "w+", encoding="utf-8") as karma_log:
      karma = 0
      while True:
         print(f"Текущая карма: {karma}")
         if karma >= 500:
            break
         try:
            karma += one_day()
         except KillError:
            karma_log.write("Ошибка KillError\n")
         except DrunkError:
            karma_log.write("Ошибка DrunkError\n")
         except CarCrashError:
            karma_log.write("Ошибка CarCrashError\n")
         except GluttonyError:
            karma_log.write("Ошибка GluttonyError\n")
         except DepressionError:
            karma_log.write("Ошибка DepressionError\n")


main()