from car import Car
from motorcycle import Motorcycle
from electric_scooter import ElectricScooter
from fleet import Fleet

fleet = Fleet()

car1 = Car("Toyota", 0.5)
moto = Motorcycle("Yamaha", 0.3)
scooter = ElectricScooter("Xiaomi", 0.2)

#ფლოტში დამატება
fleet.add_vehicle(car1)
fleet.add_vehicle(moto)
fleet.add_vehicle(scooter)

print("--- საწყისი სტატუსი ---")
fleet.fleet_status()

print("\n--- მოძრაობა ---")
print(car1.move(20))
print(moto.move(30))
print(scooter.move(50))
print(scooter.move(500))

print("\n--- შევსება და დატენვა ---")
print(scooter.recharge(40))
car1.refuel(15)

print("\n--- საბოლოო სტატუსი ---")
fleet.fleet_status()