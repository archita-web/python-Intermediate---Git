# list is a collection of data type that is ordered, muttable and allows duplicate element
my_list1 = ["Hockey", "Bat ball", "badmenton"]
print(my_list1)
mylist = ["cat", True, 1]
print(mylist)
mylist1 = list()
print(mylist1)
mylist2 = mylist[0]
print(mylist2)
for i in mylist:
    print(i)
if "Bat ball" in my_list1:
    print("yes")
else:
    print("no")
print(len(my_list1))
my_list1.append("Cricket")
print(my_list1)
my_list1.sort()
print(my_list1)
my_list1.clear()
print(my_list1)