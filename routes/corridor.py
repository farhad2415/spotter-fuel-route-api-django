import math

EARTH_RADIUS_MILES = 3958.8


def haversine_miles(lat1, lon1, lat2, lon2):
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    d_phi = math.radians(lat2 - lat1)
    d_lambda = math.radians(lon2 - lon1)

    a = (
        math.sin(d_phi / 2) ** 2
        + math.cos(phi1) * math.cos(phi2) * math.sin(d_lambda / 2) ** 2
    )
    return 2 * EARTH_RADIUS_MILES * math.asin(math.sqrt(a))

def sample_route(coordinates, step_miles=5):
    sampled = []
    total = 0
    last_added_mile = -step_miles
    previous = None

    for lon, lat in coordinates:
        if previous is not None:
            total += haversine_miles(previous[0], previous[1], lat, lon)

        if total - last_added_mile >= step_miles:
            sampled.append({"lat": lat, "lon": lon, "mile": total})
            last_added_mile = total

        previous = (lat, lon)

    return sampled

def build_grid(stations, cell_size=0.5):
    grid = {}
    for station in stations:
        key = (int(station["lat"] / cell_size), int(station["lon"] / cell_size))
        grid.setdefault(key, []).append(station)
    return grid
def stations_near_route(stations, coordinates, corridor_miles=25, grid=None):
    sampled = sample_route(coordinates)
    if grid is None:
        grid = build_grid(stations)
    candidates = {}

    for point in sampled:
        cell_lat = int(point["lat"] / 0.5)
        cell_lon = int(point["lon"] / 0.5)

        for d_lat in (-1, 0, 1):
            for d_lon in (-1, 0, 1):
                cell_stations = grid.get((cell_lat + d_lat, cell_lon + d_lon), [])

                for station in cell_stations:
                    distance = haversine_miles(
                        point["lat"], point["lon"],
                        station["lat"], station["lon"],
                    )

                    if distance > corridor_miles:
                        continue

                    existing = candidates.get(station["id"])
                    if existing is None or distance < existing["distance_from_route"]:
                        candidate = dict(station)
                        candidate["mile"] = point["mile"]
                        candidate["distance_from_route"] = distance
                        candidates[station["id"]] = candidate

    return sorted(candidates.values(), key=lambda s: s["mile"])