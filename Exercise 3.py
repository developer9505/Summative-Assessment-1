# Store information in a dictionary
bio = {
    "name": "Muhammad Rehan",
    "hometown": "Abu Dhabi",
    "age": 18
}
# Print the values on separate lines
print(bio["name"], bio["hometown"], bio["age"])

# Advanced version

# Take user input
name = input("Enter your full name: ")
hometown = input("Enter your hometown: ")
try:
    age = int(input("Enter your age: "))
except ValueError:
    print("Age must be a number setting default age to 0.")
    age = 0
# Store data in dictionary
bio = {
    "name": name,
    "hometown": hometown,
    "age": age
}
print(bio["name"], bio["hometown"], bio["age"])