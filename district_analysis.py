
# Maharashtra District Intelligence Explorer

# Step 1: Import libraries
import numpy as np
import pandas as pd

print("Welcome to Maharashtra District Explorer!")

# Step 2: Create district names
districts = np.array([
    "Dhule",
    "Nandurbar",
    "Nashik",
    "Pune",
    "Nagpur"
])

# Step 3: Create sample population data
# Practice values only, not official statistics
population = np.array([
    2048781,
    1648295,
    6107187,
    9429408,
    4653570
])

# Step 4: Create a DataFrame
data = pd.DataFrame({
    "District": districts,
    "Population": population
})

# Step 5: Display the data
print("\nDistrict Information:")
print(data)

# Step 6: Calculate statistics
print("\nTotal Population:", np.sum(population))
print("Average Population:", np.mean(population))
print("Highest Population:", np.max(population))
print("Lowest Population:", np.min(population))

# Find the highest population district
highest_index = np.argmax(population)

print("Highest population district:",
      districts[highest_index])