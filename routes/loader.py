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
            # TODO 2: na thakle notun station dict-e rakho
            #         name, city, state, price shoho

    return list(stations.values())