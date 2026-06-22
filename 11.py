'''Write a Python program to convert a given list of tuples to a list of lists.

Original list of tuples: [(1, 2), (2, 3), (3, 4)]
Convert the said list of tuples to a list of lists: [[1, 2], [2, 3], [3, 4]]'''

number=[(1, 2), (2, 3), (3, 4)]
newList=[]
for x in number:
    y=list(x)
    print(y)
    newList.append(y)
print(f"list of tuples : {number}")
print(f"list of lists : {newList}")