#assign a string variable and print it
my_string = "Hello, World!"
print(my_string)
print(f"string is {my_string}" )

#assign an integer variable and print it
my_integer = 42
print(my_integer)
print(f"integer is {my_integer} ok!")

#assign a float variable and print it
my_float = 3.14 
print(my_float)
print(f"float is {my_float} yes!")

#use a boolean variable to store a True/False value based on a condition and print it
a = my_integer < 10   
print(f"Is my_integer greater than 10? {a}")

#store multiple values in a list and print the list
list = [my_string, my_integer, my_float, a]
print(list)

#access and print individual elements from the list
print(f"First element: {list[0]}") 
print(f"Second element: {list[1]}")
print(f"Third element: {list[2]}")

#use a dictionary to store key-value pairs for more complex data 
my_dict = {
    "greeting": my_string,
    "number": my_integer,
    "pi": my_float,
    "is_greater_than_10": a
}
print(my_dict)

#assign multiple variables at once for concise code
x, y, z = 1, 2.5, "Python"
print(f"x: {x}, y: {y}, z: {z}")

