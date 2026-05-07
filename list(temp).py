"""
EXPERIMENT B: Conversion of Temperature from Celsius to Fahrenheit Using List Comprehension
"""
# List of temperatures in Celsius
celsius_temperatures = [0, 20, 37, 100]

# Converting Celsius to Fahrenheit using list comprehension
fahrenheit_temperatures = [(temp * 9/5) + 32 for temp in celsius_temperatures]
print("Celsius Temperatures:", celsius_temperatures)
print("Fahrenheit Temperatures:", fahrenheit_temperatures)

"""Code By Yug
Div:- A
BatchF(3)
Celsius Temperatures: [0, 20, 37, 100]
Fahrenheit Temperatures: [32.0, 68.0, 98.6, 212.0]"""