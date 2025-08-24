"""
### Structure of for_loop
n = 100   #step 3
for a in range(1,n,2):
    print(a,end=" ")
"""

"""
### This will generate numbers from 5 to 9
for x in range(5,10):
    print(x)
"""

"""
### Here 5 is initial value 10 is final value
for x in range(5,10,2):
    print(x)
"""

"""
### For loop with string
str = "Easy"
for x in str:
    print(x)
"""

"""
### For loop with list
student = ["Ravi","Rockey","Amisha"]
for x in student:
    print(x)
"""

"""
### Table of any number
no = int(input("Enter any number : "))
print("Table of ",no," is given below")
for i in range(1,11):
    print(i*no)
"""

"""
### Example:1. For loop with else
student = ["Amisha","Rinkal","Mahima"]
for name in student:
    print(name)
else:
    print("This is else block")
"""
# example:2
student = ["Amisha","Rinkal","Mahima"]
for name in student:
    if name == "Rinkal":
        break
    else:
        print(name)
else:
    print("This is else block")