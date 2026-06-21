'''
Write a program that reads a number in feet,converts it to meters, and displays the result. 
Note: 1 foot is equal to 0.305 meters.
'''
# Get the length in feet from the user
feet = float(input("Enter length in feet: "))
# Convert feet to meters
meters = feet * 0.305
# Display the result
print(f"{feet} feet is equal to {meters:.2f} meters.")