# import geopandas as gpd
# import matplotlib.pyplot as plt
# import contextily as ctx

# # Load your shapefile of glacial lakes
# lakes = gpd.read_file("data/UpperGanga_Basin.shp")

# # Load India administrative boundaries (built-in dataset or download one)
# india = gpd.read_file(gpd.datasets.get_path('naturalearth_lowres'))
# india = india[india['name'] == 'India']

# # Reproject both to same CRS (Web Mercator for mapping)
# lakes = lakes.to_crs(epsg=3857)
# india = india.to_crs(epsg=3857)

# fig, ax = plt.subplots(figsize=(10, 10))

# # Plot India boundary
# india.plot(ax=ax, color='lightgray', edgecolor='black')

# # Plot lakes
# lakes.plot(ax=ax, color='blue', markersize=2, label="Glacial Lakes")

# # Add basemap (optional)
# ctx.add_basemap(ax, source=ctx.providers.Stamen.TonerLite)

# # Decorations
# ax.set_title("Glacial Lakes in Upper Ganga Basin over India Map", fontsize=14)
# ax.legend()
# ax.axis('off')

# plt.show()

import geopandas as gpd
import matplotlib.pyplot as plt

# Load your glacial lake shapefile
lakes = gpd.read_file("data/UpperGanga_Basin.shp")

# Plot the geometries (they are already spatial polygons)
lakes.plot(figsize=(10, 10), color='blue', edgecolor='black')
plt.title("Glacial Lakes in Upper Ganga Basin")
plt.axis('off')
plt.show()
