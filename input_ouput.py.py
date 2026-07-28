# input statements:
'''
# string input
name = input('What is your name? ')

# integer input
age = int(input('Enter your age: '))
print("Hello " + name + ", you are " + str(age) + " years old.")


# example of input 
num = int(input('Enter a number: '))
print(type(num))

# float input
num2 = float(input('Enter a number: '))
print(type(num2))
'''
""""
# error handling with try and except
a = int(input('Give a value: '))
b = int(input('Give b value: '))
print(a, b, sep=",")

"""

# example 
# number = int(input("enter a number: "))
# print("you entered:",number,sep="")
'''
x,y =input("Enter a and b values:").split(",")
a= int(x)
b= int(y)
print("additon:",a+b,",substraction:",a-b,",multiplication:",a*b,",division:",a/b)
'''
# formatting output
name = input("Enter your name:")    
print(f"Hello, {name}!")

