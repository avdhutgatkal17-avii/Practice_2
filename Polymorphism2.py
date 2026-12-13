
# VEHICLE RENTAL MANAGEMENT SYSTEM
# Using Polymorphism

# Parent Class

class Vehicle:

    def __init__(self, vehicle_number, brand, customer_name):

        self.vehicle_number = vehicle_number
        self.brand = brand
        self.customer_name = customer_name

    def calculate_rent(self, days):

        return 0

    def display_details(self):

        print("\nVehicle Number:", self.vehicle_number)
        print("Brand:", self.brand)
        print("Customer Name:", self.customer_name)


# Child Class 1

class Car(Vehicle):

    def __init__(self, vehicle_number, brand, customer_name,
                 rent_per_day):

        super().__init__(vehicle_number, brand, customer_name)

        self.rent_per_day = rent_per_day

    def calculate_rent(self, days):

        return (self.rent_per_day * days) + 500

    def display_details(self):

        print("\n----- CAR DETAILS -----")

        super().display_details()

        print("Rent Per Day:", self.rent_per_day)


# Child Class 2

class Bike(Vehicle):

    def __init__(self, vehicle_number, brand, customer_name,
                 rent_per_day):

        super().__init__(vehicle_number, brand, customer_name)

        self.rent_per_day = rent_per_day

    def calculate_rent(self, days):

        return (self.rent_per_day * days) + 100

    def display_details(self):

        print("\n----- BIKE DETAILS -----")

        super().display_details()

        print("Rent Per Day:", self.rent_per_day)


# Child Class 3

class Bus(Vehicle):

    def __init__(self, vehicle_number, brand, customer_name,
                 rent_per_day, driver_charge):

        super().__init__(vehicle_number, brand, customer_name)

        self.rent_per_day = rent_per_day
        self.driver_charge = driver_charge

    def calculate_rent(self, days):

        return (self.rent_per_day * days) + (
            self.driver_charge * days
        )

    def display_details(self):

        print("\n----- BUS DETAILS -----")

        super().display_details()

        print("Rent Per Day:", self.rent_per_day)
        print("Driver Charge:", self.driver_charge)


# Child Class 4

class Truck(Vehicle):

    def __init__(self, vehicle_number, brand, customer_name,
                 rent_per_day, loading_charge):

        super().__init__(vehicle_number, brand, customer_name)

        self.rent_per_day = rent_per_day
        self.loading_charge = loading_charge

    def calculate_rent(self, days):

        return (self.rent_per_day * days) + self.loading_charge

    def display_details(self):

        print("\n----- TRUCK DETAILS -----")

        super().display_details()

        print("Rent Per Day:", self.rent_per_day)
        print("Loading Charge:", self.loading_charge)


# Creating objects

car = Car("MH15AB1234", "Toyota", "Rahul", 2000)

bike = Bike("MH15CD5678", "Honda", "Priya", 500)

bus = Bus("MH15EF9012", "Volvo", "Amit", 5000, 1000)

truck = Truck("MH15GH3456", "Tata", "Sneha", 4000, 1500)


# Storing objects in a list

vehicles = [car, bike, bus, truck]


print("\n===== VEHICLE RENTAL SYSTEM =====")

days = int(input("Enter Number of Rental Days: "))

total_collection = 0

# Runtime Polymorphism

for vehicle in vehicles:

    vehicle.display_details()

    rent = vehicle.calculate_rent(days)

    print("Rental Duration:", days, "days")

    print("Total Rental Amount:", rent)

    total_collection += rent


print("\n===== RENTAL SUMMARY =====")

print("Total Vehicles:", len(vehicles))

print("Total Collection:", total_collection)

print("Rental Calculation Completed!")
