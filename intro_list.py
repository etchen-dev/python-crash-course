arr = ["Dog", "Cat", "Fish"]
# Accessing Elements in a List arr[index]
print(arr[0])
print(arr[1])
print(arr[2])
print(arr[-1])
print(arr[-2])
print(arr[-3])

# Modifying Elements in a List arr[index] = "example"
arr[0] = "Doggy"
print(arr)

# Adding Elements in a list - append(element) / insert(index, element)
arr.append("Hamster")
print(arr)
arr.insert(0, "Turtle")
print(arr)

#Removing Elements from a list - del arr[0] arr.pop() arr.pop(index) remove(element)
del arr[0]
print(arr)
returned_element = arr.pop()
print(f"Popped Element: {returned_element} {arr}")
returned_element = arr.pop(1)
print(f"Specified index to pop {returned_element} {arr}")
arr.remove("Doggy")
print(arr)

# Organizing List - sort() sort(reverse=True) sorted(list) reverse()
arr = ["Turtle", "Dog", "Cat", "Fish"]
arr.sort() # permenantly sorts the list alphabetically
print(arr)
arr.sort(reverse=True)
print(arr)
print(sorted(arr))
print(arr)
arr = ["Turtle", "Dog", "Cat", "Fish"]
arr.reverse()
print(arr)

# Finding the length of a list - len(list)
arr = [1,2,3]
print(len(arr))
