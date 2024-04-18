import inflect

# Create an Inflect engine
p = inflect.engine()

# List of names
names = ['Alice', 'Bob', 'Charlie', 'David']

# Convert names to string with 'and' between the last two names
formatted_names = p.join(names)

# Print the formatted names
print(formatted_names)
