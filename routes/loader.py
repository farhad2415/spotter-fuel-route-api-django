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