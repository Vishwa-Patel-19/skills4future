#class defination: we will define the Energysystem class to model the energy consumption and emission factors for different buildings.
class EnergySystem:
    def __init__(self, building_name, energy_consumption, emission_factor):
        self.building_name = building_name
        self.energy_consumption = energy_consumption  # in kWh
        self.emission_factor = emission_factor        # in kg CO2 per kWh

    # def calculate_carbon_footprint(self):
    #     return self.energy_consumption * self.emission_factor
building= EnergySystem("Building A", 500, 0.5)
print(f"Building Name: {building.building_name}")
print(f"Energy Consumption: {building.energy_consumption} kWh")


# Methods: We will implement methods to calculate the carbon footprint and energy savings for each building.
class EnergySystem:
    def __init__(self, building_name, energy_consumption, emission_factor):
        self.building_name = building_name
        self.energy_consumption = energy_consumption  # in kWh
        self.emission_factor = emission_factor        # in kg CO2 per kWh

    def calculate_carbon_footprint(self):
        return self.energy_consumption * self.emission_factor

    # def calculate_energy_savings(self, new_energy_consumption):
    #     return self.energy_consumption - new_energy_consumption
    def calculate_energy_savings(self):
        return self.energy_consumption * 0.2  # Assuming a 20% energy savings for demonstration
building = EnergySystem("Building A", 500, 0.5)
carbon_footprint = building.calculate_carbon_footprint()
energy_savings = building.calculate_energy_savings()

print(f"Building Name: {building.building_name}")
print(f"Energy Consumption: {building.energy_consumption} kWh")

#Inheritance: We will extend the base class by creating a solarEnergySystem subclass to model solar energy production.
class SolarEnergySystem(EnergySystem):
    def __init__(self, building_name, energy_consumption, emission_factor, solar_production):
        super().__init__(building_name, energy_consumption, emission_factor)
        self.solar_production = solar_production  # in kWh

    def calculate_net_energy_consumption(self):
        return self.energy_consumption - self.solar_production
solar_system = SolarEnergySystem("Building B", 600, 0.5, 200)
net_energy_consumption = solar_system.calculate_net_energy_consumption()
print(f"Building Name: {solar_system.building_name}")
print(f"Energy Consumption: {solar_system.energy_consumption} kWh")

#Encapsulation: we will ensure key attributes are protected to maintain controllled access to the.
class EnergySystem:
    def __init__(self, building_name, energy_consumption, emission_factor):
        self.__building_name = building_name   
        self.__energy_consumption = energy_consumption  # in kWh
        self.__emission_factor = emission_factor        # in kg CO2 per kWh 
    # def get_building_name(self):
    #     return self.__building_name 
    def get_energy_consumption(self):
        return self.__energy_consumption
    def calculate_carbon_footprint(self):
        return self.__energy_consumption * self.__emission_factor
    # def get_emission_factor(self):
    #     return self.__emission_factor   
building = EnergySystem("Building C", 700, 0.5)
# print(f"Building Name: {building.get_building_name()}")
print(f"Energy Consumption: {building.get_energy_consumption()} kWh")

#polymorphism: we will demonstrate polymorphism by overriding the carbon footprint calculation method in the subclass to account for solar energy production.
class SolarEnergySystem(EnergySystem):
    def __init__(self, building_name, energy_consumption, emission_factor, solar_production):
        super().__init__(building_name, energy_consumption, emission_factor)
        self.__solar_production = solar_production  # in kWh

    def calculate_carbon_footprint(self):
        net_energy_consumption = self.get_energy_consumption() - self.__solar_production
        return net_energy_consumption * self._EnergySystem__emission_factor  # Accessing the protected attribute from the base class
solar_system = SolarEnergySystem("Building D", 800, 0.5, 300)
carbon_footprint = solar_system.calculate_carbon_footprint()
print(f"Building Name: {solar_system._EnergySystem__building_name}")
print(f"Carbon Footprint: {carbon_footprint} kg CO2")

