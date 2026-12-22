# A Simple Dictionary
alien_0 = {"color": "green", "points" : 5}
print(alien_0["color"])
print(alien_0["points"])

# Working with Dictionaries
basic_dictionary = {"key":"value"} # dictionary["key"] -> "value"
print(basic_dictionary["key"])
new_points = alien_0["points"]
print(f"You just gained {new_points} points!")

# Adding items to a dictionary - dictionary["new_key"] = value
alien_0["x_pos"] = 0
alien_0["y_pos"] = 25
print(alien_0)

# Empty Dictionary
empt_dict = {}
empt_dict["new_thing"] = "value"
print(empt_dict)

# Modifying Values in a Dictionary
print(alien_0)
alien_0["color"] = "yellow"
print(alien_0)

alien_0 = {"x_pos": 0, "y_pos": 25, "speed": "medium"}
print(f"Original Postion: {alien_0['x_pos']},{alien_0['y_pos']}")

if alien_0["speed"] == "slow":
    x_increment = 1
elif alien_0["speed"] == "medium":
    x_increment = 2
else:
    x_increment = 3

alien_0["x_pos"] = alien_0["x_pos"] + x_increment
print(f"New position: {alien_0['x_pos']},{alien_0['y_pos']}")

# Removing Key-Value Pairs
alien_0 = {"color": "green", "points": 5}
print(alien_0)
del alien_0["points"] 
print(alien_0)

# Using get() - dictionary.get("key", "value returned if key doesn't exist")
alien_0 = {"color": "green", "speed": "slow"}
# print(alien_0["points"]) # error because alien_0 has no key "points"
point_value = alien_0.get("points", "No point value assigned.")
print(point_value)