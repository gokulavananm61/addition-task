def add_numbers():
    try:
        numbers = input("Enter numbers separated by space: ").split()
        
        # Convert to integers
        numbers = [float(num) for num in numbers]
        
        result = sum(numbers)
        print(f"Total = {result}")

    except ValueError:
        print(" Error: Please enter only valid numbers.")

    except Exception as e:
        print(f"Unexpected error occurred: {e}")


add_numbers()
