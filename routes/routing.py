from functools import lru_cache
import requests

OSRM_URL = "https://router.project-osrm.org/route/v1/driving"
_SESSION = requests.Session()


@lru_cache(maxsize=256)
def get_route(start_lat, start_lon, finish_lat, finish_lon):
    url = f"{OSRM_URL}/{start_lon},{start_lat};{finish_lon},{finish_lat}"
    response = _SESSION.get(
        url,
        params={"overview": "simplified", "geometries": "geojson"},
        timeout=10,
    )
    response.raise_for_status()
    data = response.json()
    if data.get("code") != "Ok":
            raise ValueError("No route found")

    route = data["routes"][0]

    return {
        "distance_miles": route["distance"] / 1609.344,
        "duration_hours": route["duration"] / 3600,
        "coordinates": route["geometry"]["coordinates"],
    }