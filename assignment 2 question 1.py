# Function to find teammates (dummy function for now)
def find_teammates(number_needed):
    # Print how many teammates are needed
    print(f"Finding {number_needed} teammate(s)...")


# Function for battle royale mode
def battle_royale():
    # Read number of players from user and convert to integer
    players = int(input("Enter number of players: "))

    # A full team is 3 players, so calculate teammates needed
    teammates_needed = 3 - players

    # Only call find_teammates if more players are needed
    if teammates_needed > 0:
        find_teammates(teammates_needed)

    # Print match starting message
    print("Match starting . . .")


# Function for practice mode
def practice():
    # Read the desired map from user
    game_map = input("Enter desired map: ")

    # Print launch message with the map
    print(f"Launching practice on {game_map}")


# Main program
def main():
    # Read selected game mode
    mode = input("Enter game mode: ")

    # Check if mode is "br"
    if mode == "br":
        # Call battle royale function
        battle_royale()
    else:
        # Otherwise call practice function
        practice()


# Run the program
main()