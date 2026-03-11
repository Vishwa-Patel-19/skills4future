#apply conditional statements: Use if-else to filter climate data based on conditions like temprature or co2 levels.
climate_data = [{"city": "New York", "temperature": 30, "co2_level": 400}
                , {"city": "Los Angeles", "temperature": 25, "co2_level": 350}
                , {"city": "Chicago", "temperature": 20, "co2_level": 450}
                , {"city": "Houston", "temperature": 35, "co2_level": 500}]

high_temp_threshold = 25
high_temp_cities= [city for city in climate_data if city["temperature"] > high_temp_threshold]

print("Cities with high temperature (>30*):")
for city in high_temp_cities:
    print(f"{city['city']} - Temperature: {city['temperature']}*C, CO2 Level: {city['co2_level']} ppm")

# high_co2_threshold = 400
# for data in climate_data:
#     if data["temperature"] > high_temp_threshold and data["co2_level"] > high_co2_threshold:
#         print(f"{data['city']} has high temperature and high CO2 levels.")
#     elif data["temperature"] > high_temp_threshold:
#         print(f"{data['city']} has high temperature.")
#     elif data["co2_level"] > high_co2_threshold:
#         print(f"{data['city']} has high CO2 levels.")
#     else:
#         print(f"{data['city']} has normal temperature and CO2 levels.")


#use loop for data:implement loops to process and analyze climate data, such as calculating average or trends.
total_temp = 0
for data in climate_data:
    total_temp += data["temperature"]
average_temp = total_temp / len(climate_data)
print(f"Average Temperature: {average_temp}*C")
# Calculate average CO2 level
total_co2 = 0  
for data in climate_data:
    total_co2 += data["co2_level"]
average_co2 = total_co2 / len(climate_data)
print(f"Average CO2 Level: {average_co2} ppm")

#filter and manipulate data: use filter() and list comprehensions to filler and modify climate datasets.
high_co2_cities = list(filter(lambda x: x["co2_level"] > 400, climate_data))
print("Cities with high CO2 levels (>400 ppm):")
for city in high_co2_cities:
    print(f"{city['city']} - CO2 Level: {city['co2_level']} ppm")

#analyze data with control sturctures: identify patterns such as the city with the highest carbon footprint using control structures.
max_co2_city = max(climate_data, key=lambda x: x["co2_level"])
print(f"City with highest CO2 level: {max_co2_city['city']} - CO2 Level: {max_co2_city['co2_level']} ppm")
min_temp_city = min(climate_data, key=lambda x: x["temperature"])
print(f"City with lowest temperature: {min_temp_city['city']} - Temperature: {min_temp_city['temperature']}*C") 
