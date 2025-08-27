'''
Name: Daniel Nguyen
Date: August 25, 2025
Description: Description: This program calculates the minimum fuel needed to drive through the Prime Plains without getting stranded, collecting fuel bonuses at odd prime mile markers.

Psuedocode:

function is_odd_prime(n):
    if n <= 1:
        return false
    if n is even:
        return false
    for each i from 3 to square root of n:
        if n % i == 0:
            return false
    return true


function simulate_trip(starting_fuel):
    fuel = starting_fuel
    location = 0

    while fuel >= 0:
        print LOCATION and FUEL

        fuel -= 2.125  # fuel used to travel 1 mile
        location += 1  # move forward 1 mile

        if is_odd_prime(location):
            fuel += location  # add fuel at odd prime marker
            print "FUEL ADDED at mile", location

        if location >= 1000:
            return true  # made it far enough → success

    print "FINAL STRANDED LOCATION:", location
    return false  # ran out of fuel


# Main driver loop to find minimum starting fuel (Part 1)
for starting_fuel from 1.0, increasing by 0.01:
    if simulate_trip(starting_fuel) == true:
        print "Minimum starting fuel needed is", starting_fuel
        break

'''

import math

def is_odd_prime(n):
    if n <= 1:
        return False
    if n % 2 == 0:
        return False
    for i in range(3, int(math.sqrt(n)) + 1, 2): # check only odd divisors
        if n % i == 0:
            return False
    return True

def simulate_trip(starting_fuel):
    fuel = starting_fuel
    location = 0

    while fuel >= 0:
        print("LOCATION:", round(location, 2),
              "\nFUEL:", round(fuel, 2))

        fuel -= 2.125  # fuel used to travel 1 mile
        location += 1  # move forward 1 mile

        if is_odd_prime(location):
            fuel += location  # add fuel at odd prime marker
            print("FUEL ADDED at mile", round(location, 2))

        if location >= 1000:
            return True  # made it far enough → success
    
    print("FINAL STRANDED LOCATION:", round(location, 2))
    return False # ran out of fuel

starting_fuel = 0.0
while True:
    print("Trying starting fuel:", round(starting_fuel, 2))
    if simulate_trip(starting_fuel) == True:
        print("Minimum starting fuel needed is", round(starting_fuel, 2), "units")
        break
    starting_fuel += 0.01

# Part 2: Simulate one drop less than the minimum
print("\n--- PART 2: One drop less ---")
simulate_trip(round(starting_fuel - 0.01, 2))
print("Minimum fuel found:", round(starting_fuel, 2))
print("Simulating one drop less:", round(starting_fuel - 0.01, 2))
