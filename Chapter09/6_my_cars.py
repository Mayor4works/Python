# IMPORTING MULTIPLE CLASSES FROM A MODULE
# from car_module import Car, ElectricCar

# my_mustang = Car('ford', 'mustang', 2024)
# print(my_mustang.get_descriptive_name())

# my_leaf = ElectricCar('nissan', 'leaf', 2024)
# print(my_leaf.get_descriptive_name())



# IMPORTING AN ENTIRE MODULE
import car_module as cm

my_mustang = cm.Car('ford', 'mustang', 2024)
print(my_mustang.get_descriptive_name())

my_leaf = cm.ElectricCar('nissan', 'leaf', 2024)
print(my_leaf.get_descriptive_name())


# IMPORTING ALL CLASSES FROM A MODULE
# from car_module import *

# my_mustang = Car('ford', 'mustang', 2024)
# print(my_mustang.get_descriptive_name())

# my_leaf = ElectricCar('nissan', 'leaf', 2024)
# print(my_leaf.get_descriptive_name())
   
