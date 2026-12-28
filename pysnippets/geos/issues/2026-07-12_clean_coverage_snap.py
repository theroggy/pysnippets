"""Show side-effect of cleaning coverage with a larger snap distance.

Polygons that have a location where the are narrower than the snap distance
will be removed from the output, leading to them becoming multipolygons.
"""

import tempfile
import shutil
from pathlib import Path

import geopandas as gpd
import shapely
from matplotlib import pyplot as plt
from osgeo import gdal

gdal.UseExceptions()

# Prepare test data
tmp_dir = Path(tempfile.gettempdir()) / "geos_test_case"
tmp_dir.mkdir(parents=True, exist_ok=True)
poly = shapely.from_wkt("POLYGON ((0 0, 15 0, 15 10, 10 1, 5 1, 5 10, 0 10, 0 0))")
input_gdf = gpd.GeoDataFrame(geometry=[poly], crs="EPSG:31370")
input_path = tmp_dir / "input.gpkg"
input_gdf.to_file(input_path)

# Apply cleaning coverage
output_path = tmp_dir / "output.gpkg"
gdal.alg.vector.clean_coverage(
    input=input_path, output=output_path, snapping_distance=1.5, overwrite=True
)

# Visualize the result
output_gdf = gpd.read_file(output_path)
ax = input_gdf.plot(facecolor="green", alpha=0.5)
output_gdf.plot(ax=ax, facecolor="none", edgecolor="red", hatch="///")
plt.show()

shutil.rmtree(tmp_dir)
