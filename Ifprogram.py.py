# if statement
w = input("Give me the weather today: ")

""""
if w == "sunny":
    print("It's a beautiful day!")
    print("Let's go for a walk.")
    print("Don't forget your sunglasses.")
print("Enjoy the sunshine!")



#if else statement

if w == "sunny":
    print("It's a beautiful day!")
    print("Let's go for a walk.")
    print("Don't forget your sunglasses.")      

else:
    print("It's not sunny today.")

print("Code ended here!") 


#elif



if w == "sunny":
    print("Let's go for a walk.")
    print("Don't forget your sunglasses.")
elif w == "rainy":
    print("It's raining today.")
    print("Don't forget your umbrella.")
else:
    print("I don't know the weather today.")

print("Code ended here!") """

# nested if statement

time_of_day = "night"

if w == "sunny":
    if time_of_day == "day":
        print("you play with your car toy.")  
    else:
        print("its night time to sleep.")    
    
elif w == "rainy":
        print("you play with boat toy.")
elif w == "snowy":
         if time_of_day == "night":
            print("you play with teddy bear toy.")
        
         else:
            print("you play with snowman toy.")
else:
    print("you stay inside.")   

print("Code ended here!")
