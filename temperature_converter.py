temperature = float(input("Enter the temperature: "))
unit = input("Is it Celsius or Fahrenheit? (C/F): ").upper()

if unit == "C":
    converted = temperature * 9 / 5 + 32
    print(f"{temperature:.1f} C = {converted:.1f} F")
elif unit == "F":
    converted = (temperature - 32) * 5 / 9
    print(f"{temperature:.1f} F = {converted:.1f} C")
else:
    print("Please enter C or F.")
