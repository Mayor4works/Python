#SORTING lIST PERMANENTLY WITH SORT() METHOD
cars = ['bmw', 'audi', 'toyota', 'subaru']
cars.sort()
print(cars)

cars.sort(reverse=True)
print(cars)


# SORTING LIST TEMPORARILY WITH SORTED() METHOD
cars = ['bmw', 'audi', 'toyota', 'subaru']
print(f"Original List: {cars}")

print(f"Sorted List: {sorted(cars)}")

print(f"After Sorted Method: {cars}")



sorted_cars = sorted(cars, reverse=True)

print (f"2) Sorted List: {sorted_cars}")

print("\n")

# PRINTING A LIST IN REVERSE ORDER
cars = ['bmw', 'audi', 'toyota', 'subaru']
print(f"Original List: {cars}")

cars.reverse()
print(f"Reversed List = {cars}")


# FINDING LENGTH OF A LIST
print (f"Length of cars list = {len(cars)}")
