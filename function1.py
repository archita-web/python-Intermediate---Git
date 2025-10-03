# Function with parameters and return value
def transport(car, no_of_cars): #def define transport is a function, car is parameter, no_of_cars is parameter
    print(f"Transporting {no_of_cars} cars using {car}") #f is used to format the string print display the value of car and no_of_cars
    one_car = car / no_of_cars #one_car is a variable that stores the value of car divided by no_of_cars
    return one_car #return is used to return the value of one_car
print(transport(100, 5))

# Function without parameters and without return value
def greet(): #def define greet is a function
    print("Hello, welcome to the world of Python!") #print display the string
greet() #calling the function greet

# Function with parameters and without return value
def add(a, b): #def define add is a function, a is parameter, b is parameter
    sum = a + b #sum is a variable that stores the value of a + b
    print(f"The sum of {a} and {b} is {sum}") #f is used to format the string print display the value of a, b and sum
add(10, 20) #calling the function add with arguments 10 and 20

# Function without parameters and with return value
def multiply(): #def define multiply is a function
    a = 5 #a is a variable that stores the value of 5
    b = 10 #b is a variable that stores the value of 10
    product = a * b #product is a variable that stores the value of a * b
    return product #return is used to return the value of product
print(multiply()) #calling the function multiply and print the return value

# Lambda function
square = lambda x: x * x #lambda function that takes one parameter x and returns the value of x * x
print(square(5)) #calling the lambda function square with argument 5 and print the return value

# Recursive function
def factorial(n): #def define factorial is a function, n is parameter
    if n == 0: #if n is equal to 0
        return 1 #return is used to return the value of 1
    else: #else
        return n * factorial(n - 1) #return is used to return the value of n * factorial(n - 1)
print(factorial(5)) #calling the function factorial with argument 5 and print the return value

# Nested function
def outer_function(text): #def define outer_function is a function, text is parameter
    def inner_function(): #def define inner_function is a function
        print(text) #print display the value of text
    inner_function() #calling the function inner_function
outer_function("Hello from the outer function!") #calling the function outer_function with argument "Hello from the outer function!"

# Function with default parameters
def greet(name="Guest"): #def define greet is a function, name is parameter with default value "Guest"
    print(f"Hello, {name}!") #f is used to format the string print display the value of name
greet("Alice") #calling the function greet with argument "Alice"
greet() #calling the function greet without any argument

# Function with variable-length arguments
def sum_all(*args): #def define sum_all is a function, *args is a variable-length argument
    total = 0 #total is a variable that stores the value of 0
    for num in args: #for each num in args
        total += num #total is incremented by num
    return total #return is used to return the value of total
print(sum_all(1, 2, 3, 4, 5)) #calling the function sum_all with arguments 1, 2, 3, 4 and 5 and print the return value

# Function with keyword arguments
def display_info(name, age): #def define display_info is a function, name is parameter, age is parameter
    print(f"Name: {name}, Age: {age}") #f is used to format the string print display the value of name and age
display_info(age=25, name="Bob") #calling the function display_info with keyword arguments age and name
display_info("Charlie", 30) #calling the function display_info with positional arguments "Charlie" and 30

# Function with docstring
def multiply(a, b): #def define multiply is a function, a is parameter, b is parameter
    """This function multiplies two numbers and returns the product.""" #docstring that describes the function
    return a * b #return is used to return the value of a * b
print(multiply(3, 4)) #calling the function multiply with arguments 3 and 4 and print the return value
print(multiply.__doc__) #print the docstring of the function multiply

# Function with type hints
def divide(a: float, b: float) -> float: #def define divide is a function, a is parameter of type float, b is parameter of type float, return type is float
    return a / b #return is used to return the value of a / b
print(divide(10.0, 2.0)) #calling the function divide with arguments 10.0 and 2.0 and print the return value
print(divide.__annotations__) #print the type hints of the function divide

# Function with global variable
count = 0 #count is a global variable that stores the value of 0
def increment(): #def define increment is a function
    global count #global keyword is used to access the global variable count
    count += 1 #count is incremented by 1
    print(f"Count: {count}") #f is used to format the string print display the value of count
increment() #calling the function increment

# Function with nonlocal variable
def outer(): #def define outer is a function
    count = 0 #count is a variable that stores the value of 0
    def inner(): #def define inner is a function
        nonlocal count #nonlocal keyword is used to access the nonlocal variable count
        count += 1 #count is incremented by 1
        print(f"Count: {count}") #f is used to format the string print display the value of count
    inner() #calling the function inner
    inner() #calling the function inner
outer() #calling the function outer

# Function with closure
def make_multiplier(factor): #def define make_multiplier is a function, factor is parameter
    def multiply(number): #def define multiply is a function, number is parameter
        return number * factor #return is used to return the value of number * factor
    return multiply #return is used to return the function multiply
double = make_multiplier(2) #double is a variable that stores the function make_multiplier with argument 2
print(double(5)) #calling the function double with argument 5 and print the return value
triple = make_multiplier(3) #triple is a variable that stores the function make_multiplier with argument 3
print(triple(5)) #calling the function triple with argument 5 and print the return value

# Function with higher-order function
def apply_function(func, value): #def define apply_function is a function, func is parameter, value is parameter
    return func(value) #return is used to return the value of func(value)   
print(apply_function(lambda x: x * x, 5)) #calling the function apply_function with lambda function and argument 5 and print the return value
print(apply_function(lambda x: x + 10, 5)) #calling the function apply_function with lambda function and argument 5 and print the return value
print(apply_function(lambda x: x / 2, 5)) #calling the function apply_function with lambda function and argument 5 and print the return value and lambda function that divides the value by 2

# optional parameters
def power(base, exponent=2): #def define power is a function, base is parameter, exponent is parameter with default value 2
    return base ** exponent #return is used to return the value of base raised to the power of exponent 
print(power(5)) #calling the function power with argument 5 and print the return value
print(power(5, 3)) #calling the function power with arguments 5 and 3 and print the return value
# Function with multiple return values
def get_name_and_age(): #def define get_name_and_age is a function
    name = "Alice" #name is a variable that stores the value of "Alice"
    age = 30 #age is a variable that stores the value of 30
    return name, age #return is used to return the values of name and age
name, age = get_name_and_age() #name and age are variables that store the return values of the function get_name_and_age
print(f"Name: {name}, Age: {age}") #f is used to format the string print display the value of name and age

# Function with argument unpacking
def display_info(name, age, city): #def define display_info is a function, name is parameter, age is parameter, city is parameter
    print(f"Name: {name}, Age: {age}, City: {city}") #f is used to format the string print display the value of name, age and city
info = ("Bob", 25, "New York") #info is a variable that stores the tuple of values "Bob", 25 and "New York"
display_info(*info) #calling the function display_info with argument unpacking of the tuple info

# Function with keyword-only arguments
def display_info(name, age, *, city): #def define display_info is a function, name is parameter, age is parameter, city is keyword-only parameter
    print(f"Name: {name}, Age: {age}, City: {city}") #f is used to format the string print display the value of name, age and city
display_info("Charlie", 30, city="Los Angeles") #calling the function display_info with arguments "Charlie", 30 and keyword argument city

# Function with positional-only arguments   
def display_info(name, age, /, city): #def define display_info is a function, name is positional-only parameter, age is positional-only parameter, city is parameter
    print(f"Name: {name}, Age: {age}, City: {city}") #f is used to format the string print display the value of name, age and city
display_info("David", 35, "Chicago") #calling the function display_info with arguments "David", 35 and "Chicago"

# Function with annotations
def display_info(name: str, age: int, city: str) -> None: #def define display_info is a function, name is parameter, age is parameter, city is parameter
    print(f"Name: {name}, Age: {age}, City: {city}") #f is used to format the string print display the value of name, age and city
display_info("Eve", 28, "San Francisco") #calling the function display_info with arguments "Eve", 28 and "San Francisco"
print(display_info.__annotations__) #print the annotations of the function display_info

# Function with a generator
def count_up_to(n): #def define count_up_to is a function, n is parameter
    count = 1 #count is a variable that stores the value of 1
    while count <= n: #while count is less than or equal to n
        yield count #yield is used to return the value of count
        count += 1 #count is incremented by 1
for number in count_up_to(5): #for each number in the generator count_up_to with argument 5
    print(number) #print display the value of number

# Function with a decorator
def decorator_function(original_function): #def define decorator_function is a function, original_function is parameter
    def wrapper_function(): #def define wrapper_function is a function
        print("Wrapper executed before the original function.") #print display the string
        original_function() #calling the original function
        print("Wrapper executed after the original function.") #print display the string
    return wrapper_function #return is used to return the wrapper_function
@decorator_function #@ is used to apply the decorator_function to the original_function
def original_function(): #def define original_function is a function
    print("Original function executed.") #print display the string
original_function() #calling the original_function which is now decorated by decorator_function

# Function with a class method
class MyClass: #def define MyClass is a class
    @classmethod #@ is used to apply the classmethod decorator
    def class_method(cls): #def define class_method is a class method, cls is parameter
        print("This is a class method.") #print display the string
    @staticmethod #@ is used to apply the staticmethod decorator
    def static_method(): #def define static_method is a static method
        print("This is a static method.") #print display the string
MyClass.class_method() #calling the class method class_method of MyClass
MyClass.static_method() #calling the static method static_method of MyClass

# Function with a static method
class MyStaticClass: #def define MyStaticClass is a class
    @staticmethod #@ is used to apply the staticmethod decorator
    def static_method(): #def define static_method is a static method
        print("This is a static method in MyStaticClass.") #print display the string    
MyStaticClass.static_method() #calling the static method static_method of MyStaticClass

# Function with a property
class MyPropertyClass: #def define MyPropertyClass is a class
    def __init__(self, value): #def define __init__ is a constructor, value is parameter
        self._value = value #_value is a private variable that stores the value
    @property #@ is used to apply the property decorator
    def value(self): #def define value is a property method
        return self._value #return is used to return the value of _value
    @value.setter #@ is used to apply the setter decorator for the property
    def value(self, new_value): #def define value is a setter method, new_value is parameter
        self._value = new_value #_value is set to new_value
    @value.deleter #@ is used to apply the deleter decorator for the property
    def value(self): #def define value is a deleter method
        del self._value #_value is deleted
my_property = MyPropertyClass(10) #my_property is a variable that stores the instance of MyPropertyClass with value 10
print(my_property.value) #print display the value of my_property.value
my_property.value = 20 #setting the value of my_property.value to 20
print(my_property.value) #print display the value of my_property.value after setting it to 20
del my_property.value #deleting the value of my_property.value      
try:
    print(my_property.value) #trying to print the value of my_property.value after deleting it
except AttributeError:
    print("Value has been deleted.")    #print display the string if an AttributeError occurs

# Function with a context manager
from contextlib import contextmanager #importing contextmanager from contextlib

@contextmanager
def my_context_manager():
    print("Entering the context.")
    yield
    print("Exiting the context.")

with my_context_manager():
    print("Inside the context.")    #print display the string inside the context

# Function with a coroutine
import asyncio #importing asyncio   

async def my_coroutine():
    print("Inside the coroutine.")
    await asyncio.sleep(1)
    print("Exiting the coroutine.")
async def main():
    await my_coroutine() #calling the coroutine my_coroutine
asyncio.run(main()) #running the main coroutine which calls my_coroutine

# Function with a callback
def callback_function(result): #def define callback_function is a function, result is parameter
    print(f"Callback executed with result: {result}") #print display the value of result
def main_function(callback): #def define main_function is a function, callback is parameter
    result = 42 #result is a variable that stores the value of 42
    callback(result) #calling the callback function with result
main_function(callback_function) #calling the main_function with callback_function as argument

# Function with a generator expression
def generate_squares(n): #def define generate_squares is a function, n is parameter
    return (x * x for x in range(n)) #return is used to return a generator expression that generates squares of numbers from 0 to n-1
for square in generate_squares(5): #for each square in the generator expression generated by generate_squares with argument 5
    print(square) #print display the value of square

# Function with a list comprehension
def get_even_numbers(n): #def define get_even_numbers is a function, n is parameter
    return [x for x in range(n) if x % 2 == 0] #return is used to return a list comprehension that generates even numbers from 0 to n-1 
for even in get_even_numbers(10): #for each even in the list generated by get_even_numbers with argument 10
    print(even) #print display the value of even

# Function with a dictionary comprehension
def get_square_dict(n): #def define get_square_dict is a function, n is parameter
    return {x: x * x for x in range(n)} #return is used to return a dictionary comprehension that generates squares of numbers from 0 to n-1    
for key, value in get_square_dict(5).items(): #for each key, value in the dictionary generated by get_square_dict with argument 5
    print(f"{key}: {value}") #print display the key and value of the dictionary

# Function with a set comprehension
def get_unique_squares(n): #def define get_unique_squares is a function, n is parameter
    return {x * x for x in range(n)} #return is used to return a set comprehension that generates unique squares of numbers from 0 to n-1   
for unique_square in get_unique_squares(5): #for each unique_square in the set generated by get_unique_squares with argument 5
    print(unique_square) #print display the value of unique_square 

# Function with a named tuple       
from collections import namedtuple #importing namedtuple from collections
Person = namedtuple('Person', ['name', 'age']) #creating a named tuple Person with fields name and age
def create_person(name, age): #def define create_person is a function, name is parameter, age is parameter
    return Person(name, age) #return is used to return a Person named tuple with name and age       
person = create_person("Frank", 40) #person is a variable that stores the Person named tuple created by create_person with arguments "Frank" and 40
print(f"Name: {person.name}, Age: {person.age}") #print display the name and age of the person named tuple

# Function with a deque 
from collections import deque

dq = deque([10, 20, 30])
dq.append(40)  # Add elements to the right
dq.appendleft(5) # Add elements to the left 
dq.extend([50, 60, 70]) # extend(iterable)
print("After extend([50, 60, 70]):", dq)
dq.extendleft([0, 5])  # extendleft(iterable)
print("After extendleft([0, 5]):", dq)
dq.remove(20)# remove method
print("After remove(20):", dq)
dq.pop()# Remove elements from the right
dq.popleft()  # Remove elements from the left
print("After pop and popleft:", dq)
dq.clear()  # deque: []  and  clear() - Removes all elements from the deque
print("After clear():", dq)

# map function
li = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
def func1(x):
    return x**x
print(list(map(func1, li)))

# list, for loop and function
li = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
def func2(x):
    return x * 2
result = []
for i in li:
    result.append(func2(i))
print(result)
