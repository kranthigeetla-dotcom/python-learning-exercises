# logical operators are used to combine conditional statements
a = 10
b = 20  
c = 3  

 # and operator is used to check if both conditions are true
if a > 5 and b > 15:
    print("Both conditions are true")

 # or operator is used to check if at least one condition is true   
if a > 5 or b > 15:
    print("At least one condition is true")

# not operator is used to reverse the logical state of its operand

if not (a > 5):
    print("a is not greater than 5")
else:
    print("a IS greater than 5 (The 'not' condition evaluated to False)")


# membership operators are used to test if a sequence is present in an object
my_list = [1, 2, 3, 4, 5]   
print ("3 is in my_list:", 3 in my_list)  # True
print ("6 is in my_list:", 6 in my_list)  # False       
print ("3 is not in my_list:", 3 not in my_list)  # False
print ("6 is not in my_list:", 6 not in my_list)  # True        

