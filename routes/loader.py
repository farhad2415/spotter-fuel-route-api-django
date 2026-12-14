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
                    "name": row["Truckstop Name"],
                    "city": row["City"],
                    "state": row["State"],
                    "price": price,
                }

    return list(stations.values())

CITIES_PATH = Path(__file__).resolve().parent.parent / "data" / "us_place_national.txt"

SUFFIXES = [" city", " town", " village", " CDP", " borough"]


def load_cities():
    cities = {}

    with open(CITIES_PATH, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter="|")

        for row in reader:
            name = row["NAME"].strip()
            state = row["USPS"].strip()

            # TODO 1: name-er shesh theke suffix bad dao
            # hint: for suffix in SUFFIXES:
            #           if name.endswith(suffix): ...

            # TODO 2: lat, lon float-e nao
            # hint: float(row["INTPTLAT"].strip())

            # TODO 3: dictionary-te rakho
            # cities[(name.lower(), state)] = (lat, lon)

    return cities