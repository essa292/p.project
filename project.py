# Essa's Age Checker Program

def check_age():
    print("Welcome to Essa's Age Checker Program!")
    age_input = input("Please enter your age: ")

    try:
        # Try converting input to integer
        age = int(age_input)

        # Check if age is a reasonable value
        if age < 0 or age > 150:
            print("❌ That doesn't seem like a valid age. Please enter a realistic number.")
        else:
            # Check if age is even or odd
            if age % 2 == 0:
                print(f"✅ Age {age} is valid and it's an EVEN number.")
            else:
                print(f"✅ Age {age} is valid and it's an ODD number.")
    except ValueError:
        # Handle non-integer inputs
        print("⚠️ Value Error: Please enter a whole number (no letters, decimals, or special characters).")

# Run the program
check_age()