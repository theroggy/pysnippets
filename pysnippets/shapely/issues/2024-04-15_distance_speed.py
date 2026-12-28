import shapely
import numpy as np
from timeit import timeit

points = shapely.points(np.random.rand(4000, 2))


def shapely_distance():
    return shapely.distance(points, points.reshape(-1, 1))


def numpy_linalg_distance():
    assert (shapely.get_type_id(points) == 0).all()
    coords = shapely.get_coordinates(points)
    return np.linalg.norm(coords[:, None] - coords, axis=2)


def numpy_explicit_distance():
    assert (shapely.get_type_id(points) == 0).all()
    coords = shapely.get_coordinates(points)
    delta_x = coords[:, None, 0] - coords[:, 0]
    delta_y = coords[:, None, 1] - coords[:, 1]
    return np.sqrt(delta_x**2 + delta_y**2)


for name, benchmark in (
    ("Shapely", shapely_distance),
    ("NumPy linalg", numpy_linalg_distance),
    ("NumPy explicit", numpy_explicit_distance),
):
    elapsed = timeit(benchmark, number=1)
    print(f"{name}: {elapsed:.3f} s")
