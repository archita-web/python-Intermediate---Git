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
o.subtract(Counter('geez'))  # subtracts counts, but keeps only results with positive counts
print(o)
q.update(r)  # adds counts from another counter
print(q)
print(o['z'])  # returns the count of 'z', which is 0 if 'z' is not found
print(sum(o.values()))  # returns the total of all counts
print(o.clear())  # clears the counter
print(o)
print(o + p)
print(o - p)
print(o & p)
print(o | p)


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
print(pt1.x, pt1.y)

point1 = namedtuple('point', ('x', 'm'))
pt2 = point1(3, 4)
print(pt2)
print(pt2.x, pt2.m)
access = pt2[0] + pt2[1]
print(access)

point2 = namedtuple('point', 'a b', rename=True) # rename=True will rename invalid field names to _0, _1, etc.          
pt3 = point2(5, 6)
print(pt3)  
print(pt3.a, pt3.b)

# The following line is incorrect: set as field names is not allowed
# point3 = namedtuple('point', {'a', 'b', 'a'}) # This will raise an error
# Instead, use a list or tuple of field names:
point3 = namedtuple('point', ['a', 'b'])
pt4 = point3(7, 8)
print(pt4)
print(pt4.a, pt4.b)
print(pt4._fields) # returns a tuple of field names
print(pt4._asdict()) # returns an OrderedDict of field names and values
point3._make = (82, 85, 90) # renaming fields
print(point3._make)


point4 = namedtuple('point', ['x', 'y'], rename=True)
pt5 = point4(9, 10)
print(pt5)
print(pt5.x, pt5.y) 

point5 = namedtuple('point', 'x y')          
pt6 = point5(x=11, y=12)    
print(pt6)
print(pt6.x, pt6.y)

# deque examples (corrected)
l = deque()
l.append(1)
l.append(2)
l.append(3)
print(l)
l.pop()
print(l)
l.appendleft(0)
print(l)
mn = deque([4, 5, 6])
print(mn)
no = deque('abc')
print(no)
no.extend('def')
print(no)
no.extendleft('xyz') # note the order of elements will be reversed
print(no)
no.rotate(2) # rotates the deque n steps to the right. If n is negative, rotates to the left.
print(no)
op = deque('123456789', maxlen=5) # maxlen is the maximum number of elements allowed in the deque. If the deque is full, the oldest elements are removed.
print(op)
pq = deque(['lena', 'mike', 'john']) # deque can also be initialized with a list
print(pq)
pr = deque(['lia', 'mike', 'join']) # deque can also be initialized with a list
print(pr)
rs = deque((72, 83, 94)) # deque can also be initialized with a tuple
print(rs)
rs.clear() # clears the deque
print(rs)
rs.append(100)
rs.append(200)
print(rs)