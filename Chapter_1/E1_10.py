'''
Assume a runner runs 2.5 km miles in 23 minutes and 45 seconds. Write a program that displays the average speed in kilometres per hour.
'''
distance_km = 2.5
time_minutes = 23 + 45/60
time_hours = time_minutes / 60
average_speed_kmh = distance_km / time_hours
print("Average speed in km/h:", average_speed_kmh)