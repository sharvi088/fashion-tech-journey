#1function with no parameter
def fashion():
    print("I love fashion technology!")

fashion()
fashion()
#2function with parameter
def greet(name):
    print("Hello", name)

greet("Sharvari")
greet("Rushikesh")
#3additon using parameter
def add(a, b):
    print(a + b)

add(5, 3)

#return function
def add(a, b):
    return a + b

result = add(5, 3)
print(result)
#4 function square
def square(a):
    return a*a
result = square(4)
print(result)

#LISTS add , remove
numbers = [10, 20, 30]
numbers.remove(20)
numbers.append(50)
print(numbers)
#lists update
numbers = [10, 20, 30]
numbers[0] = 50
print(numbers)

#tuple 
colours = ("Purple", "Pink", "Blue")
print(colours[0])
#Dictionaries
student = {
    "name": "Sharvari",
    "age": 18,
    "course": "AI & ML"
}

student["age"] = 19
student["city"] = "Pune"
print(student)
print(student["course"])

#lists
fruits = ["apple", "mango", "banana"]
print(fruits[1])