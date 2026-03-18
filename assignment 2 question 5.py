# ----- "math_operations module" part -----

# Function to add two numbers
def add(a, b):
    # Return the sum
    return a + b


# Function to multiply two numbers
def multiply(a, b):
    # Return the product
    return a * b


# ----- "main program" part -----

def main():
    # Use the add function
    result_add = add(5, 7)
    print("Sum:", result_add)

    # Use the multiply function
    result_multiply = multiply(5, 7)
    print("Product:", result_multiply)


# Run the program
if __name__ == "__main__":
    main()