import re
# TODO здесь писать код
def main():
    numbers_car = 'А578ВЕ777 ОР233787 К901МН666 СТ46599 СНИ2929П777 666АМР666'

    private_auto = re.findall(r"\b[АВЕКМНОРСТУХ]\d{3}[АВЕКМНОРСТУХ]{2}\d{2,3}\b", numbers_car)

    taxi_auto = re.findall(r"\b[АВЕКМНОРСТУХ]{2}\d{3}\d{2,3}\b", numbers_car)


    print("Список номеров частных автомобилей:", private_auto)
    print("Список номеров такси:", taxi_auto)

if __name__ == '__main__':
    main()