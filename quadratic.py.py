# input a, b, c
a=int(input("Give a:"))
b=int(input("Give b:"))
c=int(input("Give c:")) 

#root1 = (-b + (b**2 - 4*a*c)**0.5)/(2*a)
#root2 = (-b - (b**2 - 4*a*c)**0.5)/(2*a)
#print(f"The roots of the quadratic equation are: {root1} and {root2}")

root1=0
root2=0

d= b**2-4*a*c
root1=(-b + (d)**0.5)/(2*a)
root2=(-b - (d)**0.5)/(2*a)

print(f"The roots of the quadratic equation are: {root1},{root2}")
