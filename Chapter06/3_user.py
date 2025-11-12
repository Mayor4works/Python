# LOOPING THROUGH A DICTIONARY 

# LOOPING THROUGH ALL KEY-VALUE PAIRS
# EXAMPLE 1
user_0 = {
    'username': 'efermi',
    'first': 'enrico',
     'last': 'fermi',
    }


for key, value in user_0.items():
   print(f"\nKey: {key}")
   print(f"Value: {value}")


# EXAMPLE 2
favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python',
    }

print("\n")
for name, language in favorite_languages.items():
    print(f"{name.title()}'s favorite language is {language.title()}\n")


# LOOPING THROUGH ALL KEYS IN DICTIONARY
for name in favorite_languages.keys():
    print(name.title())


    favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python',
    }


friends = ['phil', 'sarah']

for name in favorite_languages.keys():
 print(f"Hi {name.title()}.")

 if name in friends:
     language = favorite_languages[name].title()
     print(f"\t{name.title()}, I see you love {language}!")


print("\n")

if 'erin' not in favorite_languages.keys():
    print("Erin, please take our poll!")



# LOOPING THROUGH DICTIONARY KEYS IN PARTICULAR ORDER
favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python',
    }

for name in sorted(favorite_languages.keys()):
    print(f"{name.title()}, thank you for taking the poll.")




# LOOPING TNROUGH THE VALUES IN A DICTIONARY
favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python',
    }

print("\nThe following languages have been mentioned:")
for language in favorite_languages.values():
    print(language.title())

print("\nUnique Values:")
for language in set(favorite_languages.values()):
    print(language.title())

    