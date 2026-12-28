import shapely
from shapely.geometry import Polygon

polygon = Polygon(
    shell=[(0, 0), (10, 0), (10, 10), (0, 10)],
    holes=[[(2, 2), (8, 2), (8, 8), (2, 8)]],
)

buffered = polygon.buffer(1e-15) #, cap_style='flat')# , join_style='mitre')

print(f"{polygon.is_valid=}")
print(f"{len(polygon.interiors)=}")
print(f"{len(buffered.interiors)=}")
# print(f"{polygon.wkt=}")
# print(f"{buffered.wkt=}")
