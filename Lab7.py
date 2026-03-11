#Numpy arrays: we will create a Numpy array to efficiently store and manipulate numerical data for energy consumption(in kwh) from different renewable energy sources.

import numpy as np

# Create a Numpy array to store energy consumption data
energy_consumption = np.array([1500, 2300, 1800, 2200, 1700])  # in kWh
print("Energy Consumption (kWh):", energy_consumption)  

# Calculate total energy consumption
total_consumption = np.sum(energy_consumption)
print("Total Energy Consumption (kWh):", total_consumption)

# Calculate average energy consumption  
average_consumption = np.mean(energy_consumption)
print("Average Energy Consumption (kWh):", average_consumption) 

# Calculate the percentage contribution of each energy source
percentage_contribution = (energy_consumption / total_consumption) * 100
print("Percentage Contribution of Each Energy Source (%):", percentage_contribution)

# Calculate the standard deviation of energy consumption
std_dev_consumption = np.std(energy_consumption)
print("Standard Deviation of Energy Consumption (kWh):", std_dev_consumption)

#Reshape the array (to 5 rows and 1 column )
reshaped_consumption = energy_consumption.reshape(5, 1)
print("Reshaped Energy Consumption (5 rows, 1 column):\n", reshaped_consumption)