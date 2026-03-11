#understand and implement the function and lambda functions.
def calculate_heat_index(temperature, humidity):
    # Simple formula for heat index calculation
    return temperature + 0.1 * humidity
result = calculate_heat_index(30, 70)
print(f"Heat Index: {result}")


# To create the function that calculates the carbon footprint based on energy consumption (in kWh) and the emission factor (in kg CO2 per kWh).
energy_consumption = 500  # in kWh
emission_factor = 0.5     # in kg CO2 per kWh
def calculate_carbon_footprint(energy_consumption, emission_factor):
    return energy_consumption * emission_factor
carbon_footprint = calculate_carbon_footprint(energy_consumption, emission_factor)
print(f"Carbon Footprint: {carbon_footprint} kg CO2")

#To create the lambda function to filter out cities where the carbon footprint is below a sustainable threshold (e.g.,below 100 kg CO2).
sustainable_threshold = 100
cities = [
    {"city": "City A", "carbon_footprint": 80},
    {"city": "City B", "carbon_footprint": 120},
    {"city": "City C", "carbon_footprint": 90},
    {"city": "City D", "carbon_footprint": 150}
]
sustainable_cities = list(filter(lambda x: x["carbon_footprint"] < sustainable_threshold, cities))
print("Cities with carbon footprint below sustainable threshold:")
for city in sustainable_cities:
    print(f"{city['city']} - Carbon Footprint: {city['carbon_footprint']} kg CO2")