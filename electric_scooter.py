from vehicle import Vehicle

class ElectricScooter(Vehicle):
    def __init__(self, brand, fuel_efficiency):
        super().__init__(brand, fuel_efficiency)
        self.battery_level = 100

    def move(self, distance):
        energy_needed = distance * self._fuel_efficiency

        if energy_needed > self.battery_level:
            return f"{self.brand} სკუტერს არ აქვს საკმარისი ბატარეა!"

        self.battery_level -= energy_needed
        return f"{self.brand} სკუტერმა გაიარა {distance} კილომეტრი"

    def recharge(self, amount):
        if amount < 0:
            return "დამუხტვის რაოდენობა არ შეიძლება იყოს უარყოფითი"

        self.battery_level = min(100, self.battery_level + amount)
        return f"{self.brand} სკუტერი დაიტენა {self.battery_level}%-მდე"

    def get_fuel_level(self):
        return self.battery_level

    def __str__(self):
        return(f"ტიპი: ელექტროსკუტერი | ბრენდი: {self.brand} | "
               f"ბატარეის დონე: {self.battery_level}%")