# making the 12th program in a function
'''Write a Python program to compute the sum of all the elements of each tuple stored inside a list of tuples.
Original list of tuples:
[(1, 2), (2, 3), (3, 4)]
Sum of all the elements of each tuple stored inside the said list of tuples:
[3, 5, 7]
Original list of tuples:
[(1, 2, 6), (2, 3, -6), (3, 4), (2, 2, 2, 2)]
Sum of all the elements of each tuple stored inside the said list of tuples:
[9, -1, 7, 8]'''
def sumListOfTuple(number):
    sumList=[]
    for x in number:
        sum=0
        for y in x:
            sum=sum+y
        sumList.append(sum)
    print(sumList)
    

number = [(1, 2), (2, 3), (3, 4)]
sumListOfTuple(number)

number2=[(1, 2, 6), (2, 3, -6), (3, 4), (2, 2, 2, 2)]
sumListOfTuple(number2)