class Fleet:
    def __init__ (self):
        self.vehicles = []

    def add_vehicle(self, vehicle):
        self.vehicle.appent(vehicle)

    def fleet_status(self):
        for vehicle in self.vehicles:
            print(f"{vehicle} | დონე: {vehicle.get_fuel_level()}")
            