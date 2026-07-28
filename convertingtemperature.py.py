 # converting temperature units
'''
temperature = float(input("Enter temperature: "))
unit = input("Enter unit (C for Celsius, F for Fahrenheit): ")

if unit == "C":
    converted_temp = (temperature * 9/5) + 32
    print(f"Temperature in Fahrenheit: {converted_temp}")
elif unit == "F":
    converted_temp = (temperature - 32) * 5/9
    print(f"Temperature in Celsius: {converted_temp}")
else:
    print("Invalid unit. Please enter 'C' for Celsius or 'F' for Fahrenheit.")
'''

temperature = float(input("Enter temperature: "))

C= (temperature - 32) * 5/9
F= (temperature * 9/5) + 32

print(f"Temperature in Celsius: {C}")
print(f"Temperature in Fahrenheit: {F}")
