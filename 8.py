# Write a Python program to check if a specified element is present in a tuple using the in operator.
name =("Z","a","r","q","a"," ","K","h","a","l","i","d")
x=input("Enter the letter you want to find : ")
for i in name:
    if i==x:
        print(f"Yes there is {x} in {name}")
print("Error")