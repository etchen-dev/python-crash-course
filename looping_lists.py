# Looping Through a List
animals = ["Zebra", "Giraffe", "Lion", "Hyena"]
for animal in animals:
    print(animal)

# Indentation Matters
for animal in animals:
    print(f"I love {animal}s")
    print(f"I hope I can see more {animal}s next time!")

print("This safari was so fun.")

# for animal in animals:
# print("This is wrong")

for animal in animals:
    print(f"I love {animal}s")
print(f"I hope I can see more {animal}s next time!") # Valid syntax but logical error if you are trying to include both print in loop

# Unneccessary Indents
# message = "Hello World"
#     print(message)

for animal in animals:
    print(f"I love {animal}s")
    
    print(f"I hope I can see more {animal}s next time!") # Valid syntax but a logical error if you are excluding the second print from loop

# for animal in animals <- missing colon is a syntax error
#     print(animal)

# Generating Numerical Lists
for i in range(5):
    print(i)
for i in range(1, 5):
    print(i)

numbers = list(range(0,5))
print(numbers)

even_nums = list(range(2,11,2))
print(even_nums)

square_nums = []
for i in range(1,11):
    square = i ** 2
    square_nums.append(square)
print(square_nums)

# More concisely
square_nums = []
for i in range(1,11):
    square_nums.append(i ** 2)
print(square_nums)

# List Comprehension
square_nums = [x ** 2 for x in range(1,11)]
print(square_nums)

# Simple Statics
print(min(square_nums))
print(max(square_nums))
print(sum(square_nums))

# Working With Parts of a List
players = ["Lebron", "Michael", "Kobe", "Shaq", "Stephen"]
print(players[0:3])
print(players[1:4])
print(players[2:5])
print(players[:3])
print(players[2:])
print(players[-2:])
print(players[:-3])

print("The first three players on my list")
for player in players[0:3]:
    print(player)

# Copying Lists
my_foods = ["Pizza", "Cake", "Spaghetti"]
friends_foods = my_foods[:]
print(my_foods)
print(friends_foods)
my_foods.append("Noodles")
print(my_foods)
friends_foods.append("Tacos")
print(friends_foods)

friends_foods = my_foods # this passes a reference to the original list meaning that they are looking at the same list in memory
friends_foods.append("Chocolate")
my_foods.append("Spring Rolls")
print(my_foods)
print(friends_foods)

# Tuples
dimensions = (200, 50)
print(dimensions[0])
print(dimensions[1])
# dimensions[0] = 250 throws an error stating that tuples don't support item assignement

my_tuple = (1,)

for dimension in dimensions:
    print(dimension)

dimensions = (400, 100) # This is ok because we are reassigning the whole variable
for dimension in dimensions:
    print(dimension)