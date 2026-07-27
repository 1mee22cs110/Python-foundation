# Temperature Converter

temp = float(input("Enter temperature: "))
unit = input("Enter Unit (C/F/K): ").upper()

if unit == "C":
    fahrenheit = (temp * 9/5) + 32
    kelvin = temp + 273
    print("Temperature in Fahrenheit:", fahrenheit, "F")
    print("Temperature in Kelvin:", kelvin, "K")

elif unit == "F":
    celsius = (temp - 32) * 5/9
    kelvin = celsius + 273
    print("Temperature in Celsius:", round(celsius, 2), "C")
    print("Temperature in Kelvin:", round(kelvin, 2), "K")

elif unit == "K":
    celsius = temp - 273
    fahrenheit = (celsius * 9/5) + 32
    print("Temperature in Celsius:", round(celsius, 2), "C")
    print("Temperature in Fahrenheit:", round(fahrenheit, 2), "F")

else:
    print("Invalid Unit! Please enter C, F, or K.")