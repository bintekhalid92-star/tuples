# Write a Python program to compute the product of all numbers in a tuple using a for-loop.
def productTuple(numbers):
    num=list(numbers)
    product=1
    for x in num:
        product=product*x
    print(f"product of a tuple is {product}")
    
user_input = input("Enter items separated by spaces: ")
my_tuple = tuple(user_input.split())
productTuple(my_tuple)