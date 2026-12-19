# If Statements
cars = ["audi", "bmw", "subaru", "toyota"]
for car in cars:
    if car == 'bmw':
        print(car.upper())
    else:
        print(car.title())

# Conditional Tests - Expressions that evaluate to True or False
my_car = "bmw"
print(my_car == 'bmw') # True
my_car = "audi"
print(my_car == 'bmw') # False

# Equality is case sensitive a == b
animal = "Turtle"
print(animal == 'turtle') # False
print(animal.lower() == 'turtle') # True

# Checking For Inequality a != b
topping = "mushrooms"
if topping != 'anchovies': # Returns True if topping is not equal to anchovies False otherwise
    print("Hold the anchovies")

# Numerical Comparisons
age = 18
print(age == 18) # True

answer = 17
if answer != 42: # 17 != 42 returns True so print statement executes
    print("That is not the correct answer")

# Other Mathematical Comparisons < <= > >=
age = 20
print(age < 21) # True
print(age <= 21) #True
print(age > 21) # False
print(age >= 21) # False

# Checking Multiple Conditions - expr_1 and expr_2 expr_1 or expr_2 
age_0 = 22
age_1 = 18
# expr_1 and expr_2 returns True if both expressions return True, False otherwise
print(age_0 >= 21 and age_1 >=21) 
# expr_1 or expr_2 returns True if at least 1 or both expression returns True, False otherwise
print(age_0 >= 21 or age_1 >=21) 

# Checking Whether a Value is in a List - element in list
requested_toppings = ["mushrooms", "onions", "pineapple"]
print("mushrooms" in requested_toppings) # True
print("pepperoni" in requested_toppings) # False

# Checking Whether a Value is not in a List - element not in list
banned_users = ["Andrew", "Carolina", "David"]
user = "Marie"
if user not in banned_users:
    print(f"{user} is allowed into the server")

# Boolean Expressions - var = True var = False
game_running = True
can_edit = False

# Exercise 5-1
cars = ["bmw", "audi", "toyota", "honda"]
print("Is cars[0] == bmw? I predict True.")
print(cars[0] == 'bmw')
print("Is cars[1] = subaru? I predict False")
print(cars[1] == 'subaru')

# Exercise 5-2
favorite_fruit = "Pears"
print(favorite_fruit == "pears") # False
print(favorite_fruit.lower() == "pears") # True
print(favorite_fruit.upper() == "PEARS") # True
print(favorite_fruit.title() == "PEARS") # False

favorite_num = 5
print(favorite_num < 6) # True
print(favorite_num > 6) # False
print(favorite_num <= 6) # True
print(favorite_num >= 6) # True
print(favorite_num > 4 and favorite_num < 6) # True
print(favorite_num > 4 or favorite_num > 6) # True

animals = ["frog", "bat", "dog"]
print("frog" in animals) # True
print("frog" not in animals) # False
print("dog" not in animals) # False
print("cat" not in animals) # True

# if else statmeents

my_age = 17
if my_age >= 18:
    print("You are old enough to vote")
    print("Have you registered to vote yet?")
else:
    print("You are too young to vote.")
    print("Comeback when you've turned 18.")

# if elif else statements
my_age = 56
price = 0
if my_age < 4: 
    price = 0
elif my_age < 18:
    price = 15
elif my_age < 65:
    price = 30
else:
    price = 35
print(f"Your admission cost is ${price}")

# Exercise 5-3
alien_color = "green"
if alien_color == "green":
    print("Player earned 5 points")
    
alien_color = "red"
if alien_color == "green":
    print("Player earned 5 points")

alien_color = "yellow"
if alien_color == "green":
    print("Player earned 5 points")
else:
    print("Plater earned 10 points")

alien_color = "red"
if alien_color == "green":
    print("Player earned 5 points")
elif alien_color == "yellow":
    print("Player earned 10 points")
else:
    print("Player earned 15 points")

# Using If Statements with Lists

requested_toppings = ["mushrooms", "green peppers", "extra cheese"]

for requested_topping in requested_toppings:
    if requested_topping == "green peppers":
        print("Sorry we are out of green peppers")
    else:
        print(f"Adding {requested_topping}")

print("Finished making your pizza!")

# Checking that a list isn't empty

requested_toppings = []

if requested_toppings:
    for requested_topping in requested_toppings:
        print(f"Adding {requested_topping}")
    print("\nFinished making your pizza!")
else:
    print("Are you sure you want a plain pizza?")

# Using Multiple Lists
available_toppings = ["mushrooms", "olives", "green peppers", "pepperoni", "pineapple", "extra cheese"]

requested_toppings = ["mushrooms", "french fries", "extra cheese"]

for requested_topping in requested_toppings:
    if requested_topping in available_toppings:
        print(f"Adding {requested_topping}")
    else:
        print(f"Sorry, we don't have {requested_topping}")

print("\nFinished making your pizza!")

# Exercise 5-8, 5-8, 5-10

usernames = ["john", "mary", "tom", "alex", "admin"]

if usernames:
    for username in usernames:
        if username.lower() == "admin":
            print(f"Hello {username} would you like to see a status report?")
        else:
            print(f"Hello {username}, thank you for logging in!")
else:
    print("We need to find some users!")

current_users = ["tom", "jim", "tim"]
new_users = ["tom", "eric", "jones"]
lower_current_users = [current_user.lower() for current_user in current_users]

if new_users:
    for new_user in new_users:
        if new_user.lower() in lower_current_users:
            print(f"You will need to enter a new user name {new_user}")
        else:
            print(f"Welcome {new_user}")

num_list = list(range(1,10))
for num in num_list:
    if num == 1:
        print("1st")
    elif num == 2:
        print("2nd")
    elif num == 3:
        print("3rd")
    else:
        print(f"{num}th")