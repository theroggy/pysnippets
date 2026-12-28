import shapely
import geopandas as gpd

gdf = gpd.GeoDataFrame(data={"dct": [{1: "value"}]}, geometry=[shapely.Point()])

gdf.to_file("/tmp/pyogrio.json", engine="pyogrio")
print(repr(gpd.read_file("/tmp/pyogrio.json", engine="pyogrio").dct.loc[0]))
print(repr(gpd.read_file("/tmp/pyogrio.json", engine="pyogrio", use_arrow=True).dct.loc[0]))

gdf.to_file("/tmp/pyogrio-arrow.json", engine="pyogrio", use_arrow=True)
print(repr(gpd.read_file("/tmp/pyogrio-arrow.json", engine="pyogrio", use_arrow=True).dct.loc[0]))

# gdf.to_file("fiona.json", engine="fiona")
# print(repr(gpd.read_file("fiona.json", engine="fiona").dct.loc[0]))
