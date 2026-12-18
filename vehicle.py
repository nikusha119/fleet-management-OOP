from abc import ABC, abstractmethod

class Vehicle(ABC):
    def __init__(self, brand, fuel_efficiency):
        self.brand = brand
        self.__fuel_level = 100
        self._fuel_efficiency = fuel_efficiency
        
    def get_fuel_level(self):
        return self.__fuel_level
    
    def refuel(self, amount):
        self.__fuel_level += amount
        
    @abstractmethod
    def move(self, distance):
        pass