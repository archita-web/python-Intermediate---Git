#filter function
def is_even(n):
    return n % 2 == 0
def is_odd(n):
    return n % 2 != 0

numbers = [1, 2, 3, 4, 5, 6]
even_numbers = list(filter(is_even, numbers)) # Using filter to get even numbers
print(even_numbers)  # Output: [2, 4, 6]
odd_numbers = list(filter(is_odd, numbers)) # Using filter to get odd numbers
print(odd_numbers)  # Output: [1, 3, 5]

# difference between filter and map
# filter: filters elements based on a condition
# map: applies a function to all elements and returns the transformed elements

#lambda function
def func(x):
    return x * x + 7
print(func(3))  # Output: 16    
func_lambda = lambda x: x * x + 7
print(func_lambda(3))  # Output: 16
#lambda function is used for writting expression in single line and lambda function stands for anonymous function. it is used when we want to use function only once. It is used in higher order function like filter, map, reduce etc. it is also used when we don't want to define a function using def keyword.

def func1(x):
    func2 = lambda x: x * x + 7
    return func2(x) * 2
func3 = lambda x,y: x + y
print(func3(3, 4))  # Output: 7
print(func1(2))  # Output: 22

#lambda function with filter and map
numbers = [1, 2, 3, 4, 5, 6]
even_numbers = list(filter(lambda x: x % 2 == 0, numbers)) # Using filter to get even numbers
print(even_numbers)  # Output: [2, 4, 6]
squared_numbers = list(map(lambda x: x * x, numbers)) # Using map to get squared numbers
print(squared_numbers)  # Output: [1, 4, 9, 16, 25, 36]
#filter function is used to filter elements based on a condition and map function is used to apply a function to all elements and return the transformed elements.