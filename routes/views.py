import time
from django.shortcuts import render
from django.http import JsonResponse

from .corridor import build_grid, stations_near_route
from .fuel import plan_fuel_stops
from .loader import load_cities, load_stations_with_coordinates
from .routing import get_route

CITIES = load_cities()
STATIONS = load_stations_with_coordinates()
STATION_GRID = build_grid(STATIONS)


def parse_city(value):
    parts = [p.strip() for p in value.split(",")]
    if len(parts) != 2:
        raise ValueError("Use format: City,ST")
    return parts[0].lower(), parts[1].upper()


def route_view(request):
    start_time = time.time()

    try:
        start_key = parse_city(request.GET.get("start", ""))
        finish_key = parse_city(request.GET.get("finish", ""))
    except ValueError as error:
        return JsonResponse({"error": str(error)}, status=400)

    if start_key not in CITIES or finish_key not in CITIES:
        return JsonResponse({"error": "City not found"}, status=400)

    start_lat, start_lon = CITIES[start_key]
    finish_lat, finish_lon = CITIES[finish_key]
    try:
        route = get_route(start_lat, start_lon, finish_lat, finish_lon)
        candidates = stations_near_route(STATIONS, route["coordinates"], grid=STATION_GRID)
        plan = plan_fuel_stops(candidates, route["distance_miles"])
    except ValueError as error:
        return JsonResponse({"error": str(error)}, status=400)
    for stop in plan["stops"]:
        stop["mile"] = round(stop["mile"], 1)
        stop["price"] = round(stop["price"], 3)
        stop["gallons"] = round(stop["gallons"], 2)
        stop["cost"] = round(stop["cost"], 2)
    return JsonResponse({
    "start": request.GET.get("start"),
    "finish": request.GET.get("finish"),
    "distance_miles": round(route["distance_miles"], 2),
    "duration_hours": round(route["duration_hours"], 2),
    "stops": plan["stops"],
    "total_gallons": round(plan["total_gallons"], 2),
    "total_cost": round(plan["total_cost"], 2),
    "route_geojson": {
        "type": "LineString",
        "coordinates": route["coordinates"][::15],
    },
    "meta": {
        "response_time_ms": round((time.time() - start_time) * 1000),
        "external_api_calls": 1,
    },
})

def map_view(request):
    return render(request, "routes/map.html")