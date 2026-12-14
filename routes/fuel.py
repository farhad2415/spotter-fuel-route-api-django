TANK_GALLONS = 50
MPG = 10
MAX_RANGE_MILES = 500


def plan_fuel_stops(stations, total_distance_miles):
    stations = sorted(stations, key=lambda s: s["mile"])
    near_start = [s for s in stations if s["mile"] <= 25]
    if near_start:
        cheapest = min(near_start, key=lambda s: s["price"])
        first = dict(cheapest)
        first["mile"] = 0
        stations = [first] + [s for s in stations if s["mile"] > 25]
    elif stations:
        # Kache station na thakle prothom station-er dam-e initial fuel
        first = dict(stations[0])
        first["mile"] = 0
        stations = [first] + stations
    fuel = 0
    stops = []

    for i, station in enumerate(stations):
        cheaper = find_cheaper_station(stations, i)

        if cheaper:
            target_mile = cheaper["mile"]
        else:
            target_mile = total_distance_miles

        target_mile = min(target_mile, station["mile"] + MAX_RANGE_MILES)

        needed = (target_mile - station["mile"]) / MPG
        gallons_to_buy = max(0, needed - fuel)
        fuel += gallons_to_buy

        if gallons_to_buy > 0.01:
            stops.append({
                "name": station["name"],
                "city": station.get("city", ""),
                "state": station.get("state", ""),
                "lat": station.get("lat"),
                "lon": station.get("lon"),
                "mile": station["mile"],
                "price": station["price"],
                "gallons": gallons_to_buy,
                "cost": gallons_to_buy * station["price"],
            })

        # Porer station ba destination porjonto drive
        if i + 1 < len(stations):
            next_mile = stations[i + 1]["mile"]
        else:
            next_mile = total_distance_miles

        if next_mile - station["mile"] > MAX_RANGE_MILES:
            raise ValueError("No reachable fuel station")

        fuel -= (next_mile - station["mile"]) / MPG
    return {
        "stops": stops,
        "total_gallons": sum(s["gallons"] for s in stops),
        "total_cost": sum(s["cost"] for s in stops),
    }

def find_cheaper_station(stations, current_index):
    current = stations[current_index]

    for station in stations[current_index + 1:]:
        if station["mile"] - current["mile"] > 500:
            break
        if station["price"] < current["price"]:
            return station

    return None