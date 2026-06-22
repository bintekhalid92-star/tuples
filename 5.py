# Write a Python program to add an element to an existing tuple by converting it to a list and then back to a tuple.
number = (23,56,45,12,26,45,75)
print(f"this is a tuple : {number}")
x=list(number)
x.append(100)
print(f"this is a list with added value : {x}")
print(x)
y=tuple(x)
print(f"this is again a tuple now :  {y}")