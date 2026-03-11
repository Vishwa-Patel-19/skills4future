"""Handlling data consumption Data with Pandas : Missing values and Data preprocessing

-) Objectives (-

1. Handling Missing values: We will demonstrate how to handle missing values
   in energy consumption data by removing rows/columns,imputing values using mean/median, applying forward/backward filling, and flagging missing Data.
2. Data Preprocessing: We will normalize/standerdize the data,encode categorical variables, and impleminting feature engineering for future analysis.

"""
import pandas as pd
import numpy as np
# Create a DataFrame with some missing values
data = {

    'Energy Source': ['Solar', 'Wind', 'Hydro', 'Geothermal', 'Biomass'],
    'Consumption (kWh)': [1500, np.nan, 1800, 2200, np.nan],
    'Cost (Million $)': [0.5, 0.3, np.nan, 0.8, 0.6]
}
df = pd.DataFrame(data)
print("Original DataFrame with Missing Values:\n", df)

# Handling Missing Values
# 1. Removing rows with missing values
df_dropped_rows = df.dropna()
print("\nDataFrame after Dropping Rows with Missing Values:\n", df_dropped_rows)

# 2. Imputing missing values using mean for 'Consumption (kWh)'
mean_consumption = df['Consumption (kWh)'].fillna(df['Consumption (kWh)'].mean())
df['Consumption (kWh)'] = mean_consumption
df["Cost (Million $)"].fillna(df["Cost (Million $)"].mean(), inplace=True)
print("\nDataFrame after Imputing Missing Values with Mean:\n", df)

# 3. Forward filling missing values
df_forward_filled = df.fillna(method='ffill')
print("\nDataFrame after Forward Filling Missing Values:\n", df_forward_filled)

# create a flag column indicating missing values in 'Energy Consumption (MWh)'
df['Missing Consumption Flag'] = df['Consumption (kWh)'].isnull().astype(int)
print("\nDataFrame with Missing Consumption Flag:\n", df)

# Data Preprocessing
from sklearn.preprocessing import MinMaxScaler
# 1. Normalizing 'Consumption (kWh)' and 'Cost (Million $)'
scaler = MinMaxScaler()
df[['Consumption (kWh)', 'Cost (Million $)']] = scaler.fit_transform(df[['Consumption (kWh)', 'Cost (Million $)']])
print("\nDataFrame after Normalization:\n", df)

#2. Standardization (Z-score scaling)
from sklearn.preprocessing import StandardScaler
scaler = StandardScaler()
df[['Consumption (kWh)', 'Cost (Million $)']] = scaler.fit_transform(df[['Consumption (kWh)', 'Cost (Million $)']])
print("\nDataFrame after Standardization:\n", df)

# 3. Encoding categorical variables using one-hot encoding
df_encoded = pd.get_dummies(df, columns=['Energy Source'])
print("\nDataFrame after One-Hot Encoding:\n", df_encoded)

# 4. Feature Engineering
#Creating a new feature 'Consumption per $million
df['Consumption per $million'] = df['Consumption (kWh)'] / df['Cost (Million $)']
print("\nDataFrame after Feature Engineering:\n", df)
