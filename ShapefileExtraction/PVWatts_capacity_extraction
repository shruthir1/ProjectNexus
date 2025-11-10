import sys, os
import json
import pandas as pd
import PySAM.Pvwattsv8 as pv # import the PVWatts module from PySAM
#import fiona
import csv
import numpy as np
    
    




os.chdir('C:/Users/brand/Scale_up/')

#https://nrel-pysam.readthedocs.io/en/main/getting-started.html
 # create a new instance of the Pvwattsv8 module
df = pd.read_csv("attribute_tbl.csv")
#assign dataframe variables

canal_azimuth=df['canal_azimuth'].astype(float)
width=df["width"].astype(float)
distance_between_points=df["distance_t"].astype(float)
longitude=df['longitude'].astype(float)
latitude=df['latitude'].astype(float)

# create a new instance of the Pvwattsv8 module
pv_model = pv.new()

# get the inputs from the JSON file
with open( 'untitled_pvwattsv8.json', 'r') as f:
        pv_inputs = json.load( f )

# iterate through the input key-value pairs and set the module inputs
for k, v in pv_inputs.items():
    if k != 'number_inputs':
        pv_model.value(k, v)

# run the module
pv_model.execute()

# print results
print('Annual AC output for {capacity:,.2f} kW system is {output:,.0f} kWh.\n'.format(capacity = pv_model.value('system_capacity'), output = pv_model.Outputs.ac_annual) )

# run PVWatts for a series of nameplate capacities and azimuths

nominal_efficiency=0.19
capacity_kW = width*distance_between_points*nominal_efficiency
df['panel_azimuth_degrees'] = np.where((df['canal_azimuth']<=15), df['canal_azimuth']-90+360,np.where((df['canal_azimuth']>15)&(df['canal_azimuth']<=195),df['canal_azimuth']+90,df['canal_azimuth']-90))
panel_azimuth_degrees = df['panel_azimuth_degrees'] 
output_data = []
for capacity,azimuth in zip(capacity_kW,panel_azimuth_degrees):
    pv_model.SystemDesign.system_capacity = capacity 
    pv_model.SystemDesign.azimuth = azimuth
    pv_model.execute()
    ac_annual = pv_model.Outputs.ac_annual
    output_data.append({
 
        'panel_azimuth_degrees':azimuth,
        'Capacity_kW': capacity,
        'Annual_Energy_kWh': ac_annual,

        
        })

df_results = pd.DataFrame(output_data)
df_results.to_csv('pvwatts_capacity_azimuth_results.csv', index=False)
print("Results written to pvwatts_capacity_azimuth_results.csv")