import csv
from pathlib import Path

CSV_PATH = Path(__file__).resolve().parent.parent / "data" / "fuel-prices-for-be-assessment.csv"


def load_stations():
    stations = {}

    with open(CSV_PATH, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            station_id = row["OPIS Truckstop ID"]
            price = float(row["Retail Price"])
            

            # TODO 1: station_id age theke thakle,
            #         shudhu dam kom hole replace koro
            if station_id not in stations or price < stations[station_id]["price"]:
                stations[station_id] = {
                    "id": station_id,
                    "name": row["Truckstop Name"].strip(),
                    "city": row["City"].strip(),
                    "state": row["State"].strip(),
                    "price": price,
                }

    return list(stations.values())

CITIES_PATH = Path(__file__).resolve().parent.parent / "data" / "us_place_national.txt"

SUFFIXES = [" city", " town", " village", " CDP", " borough"]


def load_cities():
    cities = {}

    with open(CITIES_PATH, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter="\t")
        reader.fieldnames = [name.strip() for name in reader.fieldnames]
        for row in reader:
            name = row["NAME"].strip()
            state = row["USPS"].strip()

            for suffix in SUFFIXES:
                if name.endswith(suffix):
                    name = name[: -len(suffix)]
                    break
            lat = float(row["INTPTLAT"].strip())
            lon = float(row["INTPTLONG"].strip())

            cities[(name.lower(), state)] = (lat, lon)

    return cities

def load_stations_with_coordinates():
    cities = load_cities()
    stations = []

    for station in load_stations():
        key = (station["city"].lower(), station["state"])
        if key in cities:
            lat, lon = cities[key]
            station["lat"] = lat
            station["lon"] = lon
            stations.append(station)

    return stations