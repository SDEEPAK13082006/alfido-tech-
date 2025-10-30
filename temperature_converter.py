def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit"""
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit):
    """Convert Fahrenheit to Celsius"""
    return (fahrenheit - 32) * 5/9

def celsius_to_kelvin(celsius):
    """Convert Celsius to Kelvin"""
    return celsius + 273.15

def kelvin_to_celsius(kelvin):
    """Convert Kelvin to Celsius"""
    return kelvin - 273.15

def fahrenheit_to_kelvin(fahrenheit):
    """Convert Fahrenheit to Kelvin"""
    celsius = fahrenheit_to_celsius(fahrenheit)
    return celsius_to_kelvin(celsius)

def kelvin_to_fahrenheit(kelvin):
    """Convert Kelvin to Fahrenheit"""
    celsius = kelvin_to_celsius(kelvin)
    return celsius_to_fahrenheit(celsius)

def main():
    print("\nTemperature Converter")
    print("===================")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Celsius to Kelvin")
    print("4. Kelvin to Celsius")
    print("5. Fahrenheit to Kelvin")
    print("6. Kelvin to Fahrenheit")
    print("7. Exit")

    while True:
        try:
            choice = input("\nEnter your choice (1-7): ")
            
            if choice == '7':
                print("Thank you for using the Temperature Converter!")
                break
                
            if choice not in ['1', '2', '3', '4', '5', '6']:
                print("Invalid choice! Please select 1-7.")
                continue
                
            temperature = float(input("Enter the temperature to convert: "))
            
            if choice == '1':
                result = celsius_to_fahrenheit(temperature)
                print(f"{temperature}°C = {result:.2f}°F")
            elif choice == '2':
                result = fahrenheit_to_celsius(temperature)
                print(f"{temperature}°F = {result:.2f}°C")
            elif choice == '3':
                result = celsius_to_kelvin(temperature)
                print(f"{temperature}°C = {result:.2f}K")
            elif choice == '4':
                result = kelvin_to_celsius(temperature)
                print(f"{temperature}K = {result:.2f}°C")
            elif choice == '5':
                result = fahrenheit_to_kelvin(temperature)
                print(f"{temperature}°F = {result:.2f}K")
            elif choice == '6':
                result = kelvin_to_fahrenheit(temperature)
                print(f"{temperature}K = {result:.2f}°F")
                
        except ValueError:
            print("Invalid input! Please enter a valid number.")
        except Exception as e:
            print(f"An error occurred: {str(e)}")
            
if __name__ == "__main__":
    main()