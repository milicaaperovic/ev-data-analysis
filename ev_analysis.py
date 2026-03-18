# Electric Vehicle Data Analysis
# This script analyzes electric vehicle population data using Python, Pandas and Matplotlib.
# It explores manufacturers, vehicle models, EV growth over time, electric range and distribution by state.

import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("Electric_Vehicle_Population_Data.csv")

print(data.head())

data.info()

# Top 10 manufacturers
top_makes = data['Make'].value_counts().head(10)
print("\nTop 10 Electric Vehicle Manufacturers:")
print(top_makes)

# Plot top manufacturers
plt.figure(figsize=(8,5))
top_makes.plot(kind='bar')

plt.title("Top 10 Electric Vehicle Manufacturers")
plt.xlabel("Manufacturer")
plt.ylabel("Number of Vehicles")

plt.tight_layout()
plt.savefig("top_manufacturers.png")
plt.show()

# Vehicles by model year
ev_by_year = data['Model Year'].value_counts().sort_index()

print("\nElectric Vehicles by Model Year:")
print(ev_by_year)

# Plot EV growth over years
plt.figure(figsize=(8,5))
ev_by_year.plot(kind='line', marker='o')

plt.title("Growth of Electric Vehicles by Model Year")
plt.xlabel("Model Year")
plt.ylabel("Number of Vehicles")

plt.tight_layout()
plt.savefig("ev_growth_by_year.png")
plt.show()

# Top 10 EV models
top_models = data['Model'].value_counts().head(10)

print("\nTop 10 Electric Vehicle Models:")
print(top_models)

# Plot top models
plt.figure(figsize=(8,5))
top_models.plot(kind='bar')

plt.title("Top 10 Electric Vehicle Models")
plt.xlabel("Model")
plt.ylabel("Number of Vehicles")

plt.tight_layout()
plt.savefig("top_models.png")
plt.show()

# Average electric range by manufacturer
range_by_make = data.groupby('Make')['Electric Range'].mean().sort_values(ascending=False).head(10)

print("\nTop 10 Manufacturers by Average Electric Range:")
print(range_by_make)

# Plot
plt.figure(figsize=(8,5))
range_by_make.plot(kind='bar')

plt.title("Top 10 Manufacturers by Average Electric Range")
plt.xlabel("Manufacturer")
plt.ylabel("Average Electric Range (miles)")

plt.tight_layout()
plt.savefig("avg_range_by_manufacturer.png")
plt.show()

# Electric vehicles by state
ev_by_state = data['State'].value_counts().head(10)

print("\nTop 10 States by Electric Vehicles Count:")
print(ev_by_state)

# Plot
plt.figure(figsize=(8,5))
ev_by_state.plot(kind='bar', logy=True)

plt.title("Top 10 States by Electric Vehicles Count")
plt.xlabel("State")
plt.ylabel("Number of Electric Vehicles")

plt.tight_layout()
plt.savefig("ev_by_state.png")
plt.show()
