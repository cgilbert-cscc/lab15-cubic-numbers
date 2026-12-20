"""
Program: Plotting Cubic Numbers
Author: Claude Gilbert
Purpose: Generate and visualize the first 5 and first 5000 cubic numbers using matplotlib.
Starter Code: None.
Date: November 22, 2026
"""

import matplotlib.pyplot as plt

# Create a list of the first five numbers.
input_values = [1, 2, 3, 4, 5]

# Create a list containing the cubes of the first five numbers.
cubes = [1, 8, 27, 64, 125]

# Plot the first five cubic numbers.
plt.plot(input_values, cubes)

# Add a title and axis labels.
plt.title("First 5 Cubes")
plt.xlabel("Value")
plt.ylabel("Cube of Value")

# Save the plot as a PNG file.
plt.savefig("cubes_5.png")

# Display the plot.
plt.show()

input_values_5000 = list(range(1, 5001))

cubes_5000 = []

for number in input_values_5000:
    cubes_5000.append(number ** 3)

# Plot the first 5000 cubic numbers.
plt.plot(input_values_5000, cubes_5000)

# Add a title and axis labels.
plt.title("First 5000 Cubes")
plt.xlabel("Value")
plt.ylabel("Cube of Value")

# Save the plot as a PNG file.
plt.savefig("cubes_5000.png")

# Display the plot.
plt.show()