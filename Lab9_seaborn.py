"""Visualizing Renewable Energy Data with Seaborn

Objectives:
1. Pair Plot: Visualizing Relationships Between Renewable Energy Sources and Their
Consumption
2. Heatmap: Showing the Correlation Between Different Types of Energy Consumption
3. Box Plot: Comparing the Distribution of Energy Consumption Across Different Sources
4. Violin Plot: Comparing Energy Consumption Distributions
5. Regression Plot: Analyzing the Relationship Between Energy Consumption and Carbon
Emissions
6. Facet Grid: Plotting Energy Consumption Over Time for Different Regions"""

#1. Pair Plot: Visualizing Relationships Between Renewable Energy Sources and Their Consumption
import seaborn as sns
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
# Create a sample DataFrame
data = {
    'Solar': [1500, 1800, 2200, 2500, 3000, 3500],
    'Wind': [1200, 1600, 2000, 2300, 2800, 3200],
    'Hydro': [1000, 1400, 1800, 2100, 2600, 3000]
}
df = pd.DataFrame(data)
sns.pairplot(df)
plt.show()

#2. Heatmap: Showing the Correlation Between Different Types of Energy Consumption
correlation_matrix = df.corr()
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm',linewidth=0.5)
plt.title('Correlation Heatmap of Energy Consumption')
plt.show()

#3. Box Plot: Comparing the Distribution of Energy Consumption Across Different Sources
# df_melted = df.melt(var_name='Energy Source', value_name='Consumption (kWh)')
# sns.boxplot(x='Energy Source', y='Consumption (kWh)', data=df_melted)
sns.boxplot(data=df)
plt.title('Box Plot of Energy Consumption by Source')
plt.show()

#4. Violin Plot: Comparing Energy Consumption Distributions
sns.violinplot(data=df)
plt.title('Violin Plot of Energy Consumption by Source')
plt.show()

#5. Regression Plot: Analyzing the Relationship Between Energy Consumption and Carbon Emissions
# carbon_emissions = [100, 150, 200, 250, 300, 350]
# sns.regplot(x=df['Solar'], y=carbon_emissions)  
# plt.title('Regression Plot: Solar Energy Consumption vs Carbon Emissions')
# plt.xlabel('Solar Energy Consumption (kWh)')
# plt.ylabel('Carbon Emissions (kg)')
# plt.show()

#sample data for energy consumption and carbon emissions
energy_consumption = [1500, 1800, 2200, 2500, 3000, 3500]
carbon_emissions = [100, 150, 200, 250, 300, 350]
#create a dataframe with energy consumption and carbon emissions
df_reg = pd.DataFrame({'Energy Consumption (kWh)': energy_consumption, 'Carbon Emissions (kg)': carbon_emissions})
#plot regression plot   
sns.regplot(x='Energy Consumption (kWh)', y='Carbon Emissions (kg)', data=df_reg)
plt.title('Regression Plot: Energy Consumption vs Carbon Emissions')    
plt.xlabel('Energy Consumption (kWh)')
plt.ylabel('Carbon Emissions (kg)')
plt.show()

#6. Facet Grid: Plotting Energy Consumption Over Time for Different Regions
months = ['January', 'February', 'March', 'April', 'May', 'June'] 
#create a dataset for different rigions and energy consumption over months
data = pd.DataFrame({
    'Month': months * 3,
    'Energy Consumption (kWh)': [1500, 1800, 2200, 2500, 3000, 3500, 1200, 1600, 2000, 2300, 2800, 3200, 1000, 1400, 1800, 2100, 2600, 3000],
    'Region': ['North'] * 6 + ['South'] * 6 + ['East'] * 6
})
# g = sns.FacetGrid(data, col='Region', col_wrap=3, height=4)
g=sns.FacetGrid(data, col='Region', hue='Region', height=4, aspect=1)
g.map(sns.lineplot, 'Month', 'Energy Consumption (kWh)', marker='o')
plt.subplots_adjust(top=0.9)
# g.set_titles('{col_name} Region')
g.figure.suptitle('Energy Consumption Over Time by Region')
plt.show()