# collection module
# collections module implements specialized container datatypes providing alternatives to Python’s general purpose built-in containers like dict, list, set, and tuple.
# Counter, defaultdict, namedtuple, deque
import collections 
from collections import Counter, defaultdict, namedtuple, deque

# Counter is a subclass of dict that helps count hashable objects. It is an unordered collection where elements are stored as dictionary keys and their counts are stored as dictionary values.
o = Counter('O mgeez')
p = Counter({'a': 2, 'b': 3, 'c': 4}) # counts the occurrences of each element in the iterable
q = Counter(a=2, b=3, c=4) # counts the occurrences of each element in the iterable
r = Counter(['a', 'b', 'c', 'a', 'b', 'b']) # counts the occurrences of each element in the iterable
s = Counter({'a': 2, 'b': 3, 'c': 4, 'd': -1})  # negative counts are allowed
t = Counter({4, 5, 6, 4, 5, 4})  # counts the occurrences of each element in the iterable
u = Counter()  # empty counter
v = Counter((4, 5, 6, 4, 5, 4))  # counts the occurrences of each element in the iterable
print(o)
print(p)
print(q)
print(r)
print(s)
print(t)
print(u)
print(v)
print(o.most_common(2))  # returns the two most common elements
print(list(o.elements()))  # returns an iterator over elements repeating each as many times as its count
print(o['z'])  # returns the count of 'z', which is 0 if 'z' is not found
print(sum(o.values()))  # returns the total of all counts
print(o.clear())  # clears the counter
print(o)

# defaultdict is a subclass of dict that calls a factory function to supply missing values. It is a dictionary-like object which provides all methods provided by a dictionary but takes a first argument (default_factory) as a default data type for the dictionary.
# Using defaultdict is faster than doing the same using dict.set_default method.
d = defaultdict(int)
d['kite'] = 1
d['bite'] = 2
d['site'] = 3
print(d)
d['light'] += 1
print(d)

# namedtuple is a factory function for creating tuple subclasses with named fields. It returns a tuple-like object with named fields that you can access like attributes.
# It is used to create simple classes that primarily store data and provide a more readable and self-documenting alternative to regular tuples.
# It is especially useful when you want to create lightweight, immutable objects without the need to define a full class.
# namedtuple is memory efficient as it does not have per-instance dictionaries, making it more memory efficient than regular classes.
# It provides a clear and concise way to define data structures with named fields, improving code readability and maintainability.
# namedtuple instances are immutable, meaning their values cannot be changed after creation. This immutability can help prevent accidental modifications and make your code more predictable.
# namedtuple provides built-in methods like _replace(), _asdict(), and _fields that make it easy to work with the data stored in the namedtuple.
# namedtuple can be used in various scenarios, such as representing points in a 2D space, storing configuration settings, or defining simple data structures for applications.
# Example:
Point = namedtuple('Point', ['x', 'y'])
pt1 = Point(1, 2)
print(pt1)


# deque (double-ended queue) is a generalization of stacks and queues (the name is pronounced “deck” and is short for “double-ended queue”). Deques support thread-safe, memory efficient appends and pops from either side of the deque with approximately the same O(1) performance in either direction.
# Deques are a generalization of stacks and queues (the name is pronounced “deck” and is short for “double-ended queue”). Deques support thread-safe, memory efficient appends and pops from either side of the deque with approximately the same O(1) performance in either direction.
l = deque()
l.append(1)
l.append(2)
l.append(3)
print(l)
l.pop()
print(l)