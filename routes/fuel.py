TANK_GALLONS = 50
MPG = 10
MAX_RANGE_MILES = 500


def plan_fuel_stops(stations, total_distance_miles):
    stations = sorted(stations, key=lambda s: s["mile"])
    fuel = 0
    stops = []

    for i, station in enumerate(stations):
        if gallons_to_buy > 0:
            stops.append({
                "name": station["name"],
                "mile": station["mile"],
                "price": station["price"],
                "gallons": gallons_to_buy,
                "cost": gallons_to_buy * station["price"],
            })
        # 1. Samne prothom sosta station khujo
        # 2. Target hobe: sosta station, na hole destination,
        #    kintu station["mile"] + 500 er beshi na
        # 3. Target porjonto jete koto gallon lagbe hisab koro
        # 4. Tank-e ja ache bad diye baki-ta keno
        # 5. Porer station porjonto drive kore fuel komao
        ...

    return {
        "stops": stops,
        "total_gallons": ...,
        "total_cost": ...,
    }

def find_cheaper_station(stations, current_index):
    current = stations[current_index]

    for station in stations[current_index + 1:]:
        if station["mile"] - current["mile"] > 500:
            break
        if station["price"] < current["price"]:
            return station

    return None