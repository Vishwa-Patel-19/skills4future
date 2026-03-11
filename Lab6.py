#Series creation: we will create a Pandas series to represent renewable energy sources.
import pandas as pd
renewable_energy_sources = pd.Series(["Solar", "Wind", "Hydro", "Geothermal", "Biomass"])
print("Renewable Energy Sources:")
print(renewable_energy_sources)
# for source in renewable_energy_sources:
#     print(source)

#DataFrame creation: we will create a Pandas DataFrame to organize and manage data on green technology projects.
data = {
    "Project": ["Solar Farm", "Wind Turbine", "Hydro Plant", "Geothermal Station"],
    "Location": ["California", "Texas", "Washington", "Nevada"],
    "Capacity_MW": [100, 150, 200, 50],
    "Status": ["Operational", "Under Construction", "Operational", "Planned"]
}
green_tech_projects = pd.DataFrame(data)
print("\nGreen Technology Projects DataFrame:")
print(green_tech_projects)

#Basic pandas operations: we will implement basic operations with pandas, such as accessing columns, filtering data, adding new columns and performing aggregation and grouping.
# Accessing a column
print("\nProject Names:")
print(green_tech_projects["Project"])

# Filtering data
operational_projects = green_tech_projects[green_tech_projects["Status"] == "Operational"]
print("\nOperational Projects:")
print(operational_projects)

# Adding a new column
green_tech_projects["Efficiency_%"] = [20, 35, 40, 25]
print("\nGreen Technology Projects with Efficiency:")   
print(green_tech_projects)

# Aggregation and grouping
average_capacity = green_tech_projects["Capacity_MW"].mean()
print(f"\nAverage Capacity (MW): {average_capacity}")
grouped_by_status = green_tech_projects.groupby("Status")["Capacity_MW"].sum()
print("\nTotal Capacity by Status:")
print(grouped_by_status)

