import pandas as pd
import PySAM.Pvwattsv8 as pv
import PySAM.ResourceTools as tools
import os

# Set your NREL API Key and Email
# You can set these as environment variables or define them here
NREL_API_KEY = "YOUR_NREL_API_KEY" # Replace with your API key
NREL_API_EMAIL = "your_email@example.com" # Replace with your email

# Input CSV file path
csv_file_path = 'site_data.csv'

# Output results list
results_list = []

# Read the CSV data using pandas
df = pd.read_csv(csv_file_path)

print(f"Processing {len(df)} sites...")

# Iterate over each row in the DataFrame
for index, row in df.iterrows():
    site_id = row['site_id']
    capacity = float(row['capacity_kW'])
    azimuth = float(row['azimuth_deg'])
    lat = float(row['latitude'])
    lon = float(row['longitude'])

    print(f"\n--- Running simulation for {site_id} (Capacity: {capacity} kW, Lat/Lon: {lat}, {lon}) ---")

    # 1. Initialize the PVWatts model
    # "PVWattsNone" configuration avoids loading default weather file, we will fetch it via API
    pv_system = pv.default("PVWattsNone")

    # 2. Set system design parameters
    pv_system.SystemDesign.system_capacity = capacity
    pv_system.SystemDesign.azimuth = azimuth
    pv_system.SystemDesign.array_type = 0  # 0: Fixed open rack
    pv_system.SystemDesign.tilt = lat # Use latitude for tilt for a default flat plate system

    # 3. Fetch TMY solar resource data using ResourceTools
    try:
        # This tool handles the API request and formats the data for PySAM
        solar_resource_data = tools.fetch_tmy_data(lat, lon, NREL_API_KEY, NREL_API_EMAIL)
        pv_system.SolarResource.assign({"solar_resource_data": solar_resource_data})
    except Exception as e:
        print(f"Error fetching weather data for {site_id}: {e}")
        continue # Skip to the next site if data fetching fails

    # 4. Execute the PySAM model
    pv_system.execute(0)

    # 5. Extract and store results
    annual_energy = pv_system.Outputs.ac_annual
    capacity_factor = pv_system.Outputs.capacity_factor
    
    results_list.append({
        'site_id': site_id,
        'capacity_kW': capacity,
        'latitude': lat,
        'longitude': lon,
        'annual_energy_kWh': annual_energy,
        'capacity_factor': capacity_factor
    })

    print(f"Annual Energy Output: {annual_energy:,.0f} kWh")
    print(f"Capacity Factor: {capacity_factor:.2f}%")

# Convert results to a pandas DataFrame and save to a new CSV
results_df = pd.DataFrame(results_list)
output_csv_path = 'simulation_results.csv'
results_df.to_csv(output_csv_path, index=False)

print(f"\nProcessing complete. Results saved to {output_csv_path}")

