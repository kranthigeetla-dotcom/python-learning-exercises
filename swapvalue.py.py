#swapping value without using temp variable
a=int(input("Give a: "))
b=int(input("Give b: "))
#print(f"Before swapping a={a} and b={b}")
#print(f"After swapping a={b} and b={a}")
a=a+b
b=a-b
a=a-b
print(f"After swapping a={a} and b={b}")


# swapping value using temp variable
#temp=a
#a=b
#b=temp
#print(f"After swapping a={a} and b={b}")



