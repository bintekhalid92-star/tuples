# Write a Python program to check if a tuple is long enough and then print its 4th element from the end; otherwise, print an error message.
name =("Z","a","r","q","a"," ","K","h","a","l","i","d")
print(name)
if len(name)>5:
    print(name[-4])
else:
    print("Error")