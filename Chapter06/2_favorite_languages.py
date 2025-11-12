# DICTIONARY OF SIMILAR OBJECTS

favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python',
}

language = favorite_languages['sarah'].title()
print(f"Sarah's favorite language is {language}.")


# USE GET() TO ACCESS VALUE
alien_0 = {'color': 'green', 'speed': 'slow'}
print(alien_0['points'])

point_value = alien_0.get('points', 'No point value assigned.')

print(alien_0.get("points", "No point value exists"))


