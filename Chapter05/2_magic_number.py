# NUMERICAL COMPARISONS

age = 18
print(f"Is the person atleast 18years old?: {age==18}")

age = 21
print(f"\nIs the person below 21 years old?: {age < 21}")
print(f"\nIs the person 21 years old or younger?: {age <= 21}")

print(f"\nIs the person above 21 years old?: {age > 21}")
print(f"\nIs the person atleast 21 years old?: {age >= 21}")


# CHECKING MULTIPLE CONDITIONS
# 1) USING AND OPERATOR

age_0 = 22
age_1 = 18

admission = age_0 >= 21 and age_1 >=21

print(f"\nAre both student allowed to purchase?: {admission}")



# 2) USING OR OPERATOR
age_0 = 16
age_1 = 18

admission = age_0 >= 21 and age_1 >=21
print(f"\nCan they enter the movie theatre?: {admission}")


# CHECKING WHETHER A VALUE IS IN A LIST
requested_toppings = ['mushrooms', 'onions', 'pineapple']
print(f'\nAdd mushrooms for order?: {"mushrooms" in requested_toppings}')

print(f'\nAdd pepperonis for order?: {"pepperonis" in requested_toppings}')


# CHECKING WHETHER A VALUE IS NOT IN A LIST
banned_users = ['andrew', 'carolina', 'david']
user = 'marie'

if user not in banned_users:
    print(f"\n{user.title()}, you can post a response if you wish.")
else:
    print(f"\n{user.title()}, you are not authorized to access this page anymore.")