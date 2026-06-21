'''
Write a program that reads in the side of a cube and compute 
the area in square meters and the volume in cubic meters using the
following formulas:
Area = 6 * side^2
Volume = side^3
'''
# Get the side length of the cube from the user
side_length = float(input("Enter the side length of the cube in meters: ")) 
# Calculate the area and volume of the cube
area = 6 * side_length ** 2
volume = side_length ** 3
# Display the results
print(f"The area of the cube is {area:.2f} square meters.")
print(f"The volume of the cube is {volume:.2f} cubic meters.")