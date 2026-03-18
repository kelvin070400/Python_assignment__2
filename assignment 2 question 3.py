# Function to generate and print the pyramid
def print_pyramid(n):
    # Loop through each row from 1 to n
    for i in range(1, n + 1):

        # First part: increasing numbers from 1 to i
        for j in range(1, i + 1):
            print(j, end="")  # print without moving to new line

        # Second part: decreasing numbers from i-1 down to 1
        for j in range(i - 1, 0, -1):
            print(j, end="")  # continue on same line

        # Move to the next line after finishing a row
        print()


# Function to validate user input
def get_valid_input():
    while True:
        try:
            # Ask user for input
            n = int(input("Enter a positive integer: "))

            # Check if input is valid (greater than 0)
            if n > 0:
                return n
            else:
                print("Please enter a number greater than 0.")

        # Handle non-integer input
        except ValueError:
            print("Invalid input. Please enter a valid integer.")


# Main function to organize the program
def main():
    # Get valid input from user
    n = get_valid_input()

    # Generate the pyramid
    print_pyramid(n)


# Run the program
main()