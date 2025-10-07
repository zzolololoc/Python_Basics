# TODO здесь писать код

class Property:
    """
    parent class that accepts the amount for tax calculation
    """
    def __init__(self,_worth):
        self.worth = _worth

    def calculate_tax(self):
        pass


class Apartament(Property):
    """
    hereditary class that accepts the amount for tax calculation
    """
    def calculate_tax(self):
        return self.worth / 1000


class Car(Property):
    """
    hereditary class that accepts the amount for tax calculation
    """
    def calculate_tax(self):
        return self.worth / 200


class CountryHouse(Property):
    """
    hereditary class that accepts the amount for tax calculation
    """
    def calculate_tax(self):
        return self.worth / 500


def property_inspection(Property_type, property_name):
    """
    a function that takes the name of an object (for input) and accepts the class to access
    """
    summ = 0
    while True:
        car_question = input(f"Do you have a {property_name}? (Y/N): ").upper()
        if car_question == "Y":
            summ += int(input(f"Enter {property_name} summ: "))
            tax = Property_type(summ).calculate_tax()
            return tax
        elif car_question == "N":
            return
def main():
    """
    main function
    """
    money = 0
    car_tax = 0
    apartament_tax = 0
    country_house_tax = 0
    total_tax = 0
    while True:
        try:
            money_input = int(input("Enter Money: "))
            money += money_input
            break
        except ValueError:
            print("Please enter a number.")
    while True:
        try:
            car_tax = property_inspection(Car, "car")
            print(f"Налог за машину: {car_tax}")
            total_tax += car_tax
        except ValueError:
            print("Please enter a number.")
        try:
            apartament_tax += property_inspection(Apartament, "apartment")
            print(f"Налог за апартаменты: {apartament_tax}")
            total_tax += apartament_tax
        except ValueError:
            print("Please enter a number.")
        try:
            country_house_tax += property_inspection(CountryHouse, "CountryHouse")
            print(f"Налог за дачу: {country_house_tax}")
            total_tax += country_house_tax
        except ValueError:
            print("Please enter a number.")
        while True:
            answer = input("Are these all your things? Y/N: ").upper()
            match answer:
                case "Y":break

                case "N":break

                case _:print("unknown command")
        if answer == "Y":
            break

    print(f"your taxes for cars: {car_tax}"
          f"\nYour apartment taxes: {apartament_tax}"
          f"\nYour taxes for summer cottages: {country_house_tax}"
          f"\nTotal property taxes: {total_tax}")
    if money < total_tax:
        print("You have enough to pay for your taxes!")

main()