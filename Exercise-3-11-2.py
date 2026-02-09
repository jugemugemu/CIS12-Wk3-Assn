def print_right(msg):
    spaces = 40 - len(msg)
    print(" " * spaces + msg)

print_right("Monty")
print_right("Python's")
print_right("Flying Circus")
# There should be a way to handle strings longer than 40 chars.
print_right("This sentence is longer than 40 characters.")

# Maybe rfind("", 0, 40) would be used to split a sentence by the nearest space to
# the left of the 40 character cap, making it a new line?