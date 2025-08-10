import geopandas as gpd
import pandas as pd



def data_preprocessing(gdf): 
    """
    Function to preprocess the GeoDataFrame by replacing zero values and dropping NaN values.
    """
    gdf['Area_SqKm'] = pd.to_numeric(gdf['Area_SqKm'], errors='coerce').replace(0, 0.001)
    gdf['Elv_mean'] = pd.to_numeric(gdf['Elv_mean'], errors='coerce')
    gdf['Elv_mean'] = gdf['Elv_mean'].replace(0, gdf['Elv_mean'].mean())
    gdf['Slope_mean'] = pd.to_numeric(gdf['Slope_mean'], errors='coerce').replace(0, gdf['Slope_mean'].mean())
    gdf['Thickness'] = pd.to_numeric(gdf['Thickness'], errors='coerce').replace(0, gdf['Thickness'].mean())
    
    gdf = gdf.dropna(subset=['Latitude', 'Longitude'])
    gdf['Sub_basin'] = gdf['Sub_basin'].replace(" ", "Temp_basin")
    
    return gdf

def feature_engineering(df, add_binning=True):
    
    df['Area_to_Slope'] = df['Area_SqKm'] / df['Slope_mean']
    df['Volume_Index'] = df['Area_SqKm'] * df['Thickness']

    if add_binning:
        bins = [0, 5000, 5500, float('inf')]
        labels = ['Low', 'Medium', 'High']
        df['Elevation_Class'] = pd.cut(df['Elv_mean'], bins=bins, labels=labels)

    return df