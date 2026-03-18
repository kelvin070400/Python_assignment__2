# Define Dog class
class Dog:
    # Method specific to Dog
    def make_sound(self):
        return "Woof!"


# Define Cat class
class Cat:
    # Method specific to Cat
    def make_sound(self):
        return "Meow!"


# Function that works with ANY object that has make_sound()
def process_sound(sound_object):
    # Call the method without checking the object's type
    print(sound_object.make_sound())


# Main program
def main():
    # Create objects
    dog = Dog()
    cat = Cat()

    # Pass both objects to the same function
    process_sound(dog)  # Dog object
    process_sound(cat)  # Cat object


# Run the program
main()