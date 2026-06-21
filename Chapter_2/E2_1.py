"""
Write a program that reads a value 
in miles per hour from the console and displays
it in meters per second. Note: 1 mile per hour is equal to 0.44704 meters per second.
"""
# Get the speed in miles per hour from the user
miles_per_hour = float(input("Enter speed in miles per hour: "))    
# Convert miles per hour to meters per second
meters_per_second = miles_per_hour * 0.44704
# Display the result
print(f"{miles_per_hour} miles per hour is equal to {meters_per_second:.2f} meters per second.")
