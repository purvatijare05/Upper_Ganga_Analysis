import geopandas as gpd
import pandas as pd
from DataProcessing import data_preprocessing

def CreateCSV():
    """
    Function to create a CSV file from the shapefile of glacial lakes in the Upper Ganga Basin.
    The CSV will include selected columns and will be indexed starting from 1.
    Read shapefile, preprocess, and export selected clean columns to CSV.
    """
    gdf = gpd.read_file("data/UpperGanga_Basin.shp")
    gdf = data_preprocessing(gdf)  # CLEAN FIRST!
    
    gdf.index = gdf.index + 1  # Start Sr. No. from 1
    
    selected_columns = ["Latitude", "Longitude", 'Sub_basin', "Elv_mean", "Slope_mean", "Area_SqKm", "Thickness", 'Reserve']
    df = gdf[selected_columns]
    
    df.to_csv("UpperGangaBasinData.csv", index_label="Sr. No.")

