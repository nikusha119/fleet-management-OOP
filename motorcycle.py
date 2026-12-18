from vehicle import Vehicle


class Motorcycle(Vehicle):

    def __init__(self, brand, fuel_efficiency):
        super().__init__(brand, fuel_efficiency)

    def move(self, distance):
        fuel_consumed = distance * self._fuel_efficiency

        if fuel_consumed > self.get_fuel_level():
            return f"{self.brand} motorcycle does not have enough fuel!"

        self._Vehicle__fuel_level -= fuel_consumed

        return f"{self.brand} motorcycle moved {distance} km."

    def __str__(self):
        return (
            f"Type: Motorcycle | Brand: {self.brand} | "
            f"Fuel level: {self.get_fuel_level()}"
        )
