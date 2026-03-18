# Custom exception for incomplete ledger data
class IncompleteDataError(Exception):
    # Save a message and the position where the problem happened
    def __init__(self, message, line_index=None):
        super().__init__(message)
        self.line_index = line_index


# Generator function that reads ledger lines
def read_ledger_lines(ledger_lines, start_index=0):
    # Loop through the ledger starting from the given index
    for index in range(start_index, len(ledger_lines)):
        # Remove extra spaces/newlines from the current line
        line = ledger_lines[index].strip()

        # If the line is empty, raise the custom error
        if line == "":
            raise IncompleteDataError("Empty line found in ledger", line_index=index)

        # Otherwise, yield the valid line back to the caller
        yield line


# Sample large ledger data
ledger = [
    "2026-03-01,Deposit,5000",
    "2026-03-02,Withdrawal,1200",
    "",
    "2026-03-04,Transfer,800",
    "2026-03-05,Deposit,300"
]


print("=== Safe exit example ===")

try:
    # Create the generator
    gen = read_ledger_lines(ledger)

    # Read values one by one from the generator
    for entry in gen:
        print("Processed:", entry)

# Catch the custom exception
except IncompleteDataError as error:
    print(f"Stopped processing: {error} at line {error.line_index}")


print("\n=== Resume example ===")

# Start reading from the beginning
start = 0

while start < len(ledger):
    try:
        # Create a new generator starting from the current position
        gen = read_ledger_lines(ledger, start)

        # Process entries from the generator
        for entry in gen:
            print("Processed:", entry)

        # If everything finishes, break out of the loop
        break

    except IncompleteDataError as error:
        print(f"Warning: {error} at line {error.line_index}")

        # Move to the line after the bad one so processing can resume
        start = error.line_index + 1

        # If the bad line was the last line, stop
        if start >= len(ledger):
            print("No more data to process.")
            break