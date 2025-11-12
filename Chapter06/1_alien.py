# SIMPLE DICTIONARY
alien_0 = {"color": "green", "points": 5}

print(alien_0["color"])
print(alien_0["points"])

new_points = alien_0["points"]
print(f"\nYou just earned {new_points} points!")

# ADDING NEW KEY-VALUE PAIRS 
alien_0 = {"color": "green", "points": 5}
print(f"\nOriginal Dictionary: \n{alien_0}")

alien_0["x_position"] = 0
alien_0["y_position"] = 25
print(f"\nUpdated Dictionary:\n{alien_0}\n")


# STARTING WITH AN EMPTY DICTIONARY
alien_0 = {}

alien_0['color'] = 'green'
alien_0['points'] = 5
print(alien_0)


# MODIFYING VALUES IN A DICTIONARY
# EXAMPLE 1
alien_0 = {'color': 'green'}
print(f"\nThe alien was a {alien_0['color']} color")

alien_0["color"] = "yellow"
print(f"The alien is now {alien_0["color"]}")


# EXAMPLE 2
alien_0 = {"x_position": 0, "y_position": 25, "speed": "fast"}
print(f"Original position: {alien_0["x_position"]}")

# move alien to right according to its speed
if alien_0["speed"] == "slow":
    x_increment = 1
elif alien_0["speed"] == "medium":
    x_increment = 2
else:
    x_increment = 3

# output new x position of alien
alien_0["x_position"] = alien_0["x_position"] + x_increment
print(f"\nNew X Position: {alien_0["x_position"]}\n")



# REMOVING KEY-VALUE PAIRS
alien_0 = {'color': 'green', 'points': 5}
print(alien_0)

del alien_0["points"]
print(alien_0)
