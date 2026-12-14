class Vehicle:
    def __init__(self, vehicle_number, rent_per_day):
        self.__vehicle_number = vehicle_number
        self.rent_per_day = rent_per_day

    def get_vehicle_number(self):
        return self.__vehicle_number

    def calculate_rent(self, days):
        return self.rent_per_day * days

    def display_details(self):
        print("Vehicle Number:", self.get_vehicle_number())
        print(f"Rent Per Day: ₹{self.rent_per_day}")

class Car(Vehicle):
    def __init__(self, vehicle_number, rent_per_day, number_of_seats):
        super().__init__(vehicle_number, rent_per_day)
        self.number_of_seats = number_of_seats

    def display_details(self):
        super().display_details()
        print("Number of Seats:", self.number_of_seats)

class ElectricCar(Car):
    def __init__(self, vehicle_number, rent_per_day, number_of_seats, battery_capacity):
        super().__init__(vehicle_number, rent_per_day, number_of_seats)
        self.battery_capacity = battery_capacity

    def display_details(self):
        super().display_details()
        print(f"Battery Capacity: {self.battery_capacity} kWh")

car = ElectricCar("TN36AB1234", 2500, 5, 40)
days = 3
car.display_details()
print("Rental Days:", days)
print(f"Total Rental Cost: ₹{car.calculate_rent(days)}")