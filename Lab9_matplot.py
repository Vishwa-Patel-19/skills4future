""" 
Visualizing Renewable Energy Data Using Matplotlib

 Objectives:

 1. Line Plot: Plotting Energy Consumption Over Several Months
 2. Bar Chart: Comparing Energy Consumption by Different Renewable Energy Sources
 3. Pie Chart: Showing the Share of Each Renewable Energy Source in the Total Energy
 Consumption
 4. Scatter Plot: Analyzing the Relationship Between Energy Consumption and Carbon
 Emissions
 5. Customization: Customizing a Bar Chart with Titles, Labels, Legends, and Adjust Styles

"""
#1. Line Plot: Plotting Energy Consumption Over Several Months

import matplotlib.pyplot as plt
months = ['January', 'February', 'March', 'April', 'May', 'June']
energy_consumption = [1500, 1800, 2200, 2500, 3000, 3500]
plt.plot(months, energy_consumption, marker='o', linestyle='--', color='b')
plt.title('Energy Consumption Over Several Months')
plt.xlabel('Months')    
plt.ylabel('Energy Consumption (kWh)')
#plt.grid()
plt.show()

#2. Bar Chart: Comparing Energy Consumption by Different Renewable Energy Sources
energy_sources = ['Solar', 'Wind', 'Hydro', 'Geothermal', 'Biomass']
consumption = [1500, 1800, 2200, 2500, 3000]
plt.bar(energy_sources, consumption, color=['yellow', 'green', 'blue', 'red', 'brown'])
plt.title('Energy Consumption by Renewable Energy Sources')
plt.xlabel('Energy Sources')
plt.ylabel('Energy Consumption (kWh)')
plt.show()

#3. Pie Chart: Showing the Share of Each Renewable Energy Source in the Total Energy Consumption
plt.pie(consumption, labels=energy_sources, autopct='%1.1f%%', startangle=140)
plt.title('Share of Each Renewable Energy Source in Total Energy Consumption')
plt.axis('equal')
plt.show()

#4. Scatter Plot: Analyzing the Relationship Between Energy Consumption and Carbon Emissions
carbon_emissions = [100,150, 200, 250, 300]
plt.scatter(consumption, carbon_emissions, color='purple')
plt.title('Energy Consumption vs Carbon Emissions')
plt.xlabel('Energy Consumption (kWh)')
plt.ylabel('Carbon Emissions (kg)')
plt.show()

#5. Customization: Customizing a Bar Chart with Titles, Labels, Legends, and Adjust Styles
plt.bar(energy_sources, consumption, color=['yellow', 'green', 'blue', 'red', 'brown'],edgecolor='black', linewidth=1.5)
plt.title('Customized Bar Chart: Energy Consumption by Renewable Energy Sources', fontsize=14, fontweight='bold' , color='darkblue')
plt.xlabel('Energy Sources', fontsize=12, color='darkred')
plt.ylabel('Energy Consumption (kWh)', fontsize=12, color='darkred')
#adding grid and style
plt.grid(True, linestyle='--', alpha=0.2)
plt.legend(['Energy Consumption'], loc='upper left')
plt.show()