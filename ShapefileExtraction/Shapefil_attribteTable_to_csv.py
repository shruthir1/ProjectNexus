import geopandas as gpd
import sys, os



    # Specify the path to your shapefile
    # This path should point to the .shp file, but geopandas will automatically
    # find the associated .dbf, .shx, and other files in the same directory.
os.chdir('C:/Users/brand')
shapefile_path = r'C:\Users\brand\filtered_points_fid_2_v2.shp'
output_csv_path = r'C:\Users\brand\attribute_tbl_2.csv'

    # Read the shapefile into a GeoDataFrame
gdf = gpd.read_file(shapefile_path)

        # Print the first few rows of the GeoDataFrame to inspect the data
print(gdf.head())

        # Plot the shapefile (requires matplotlib)
        # gdf.plot()
        # import matplotlib.pyplot as plt
        # plt.show()

gdf.drop(columns=['geometry']).to_csv(output_csv_path, index=False, encoding='utf-8')