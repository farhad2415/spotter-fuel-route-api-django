from django.test import SimpleTestCase

from routes.fuel import plan_fuel_stops


def station(name, mile, price):
    return {"name": name, "mile": mile, "price": price}


class FuelPlannerTests(SimpleTestCase):
    def test_cheaper_station_ahead(self):
        # Buy only enough at the expensive station to reach the cheaper one.
        stations = [
            station("Station A", 0, 4.00),
            station("Station B", 200, 3.00),
        ]

        result = plan_fuel_stops(stations, total_distance_miles=400)

        self.assertEqual(result["total_gallons"], 40)
        self.assertEqual(result["total_cost"], 140)
        self.assertEqual(result["stops"][0]["gallons"], 20)
        self.assertEqual(result["stops"][1]["gallons"], 20)

    def test_expensive_station_ahead(self):
        # Fill the tank where fuel is cheap.
        stations = [
            station("Station A", 0, 3.00),
            station("Station B", 200, 4.00),
            station("Station C", 500, 4.00),
        ]

        result = plan_fuel_stops(stations, total_distance_miles=600)

        self.assertEqual(result["total_gallons"], 60)
        self.assertEqual(result["total_cost"], 190)
        self.assertEqual(result["stops"][0]["gallons"], 50)

    def test_short_route(self):
        stations = [station("Station A", 0, 3.50)]

        result = plan_fuel_stops(stations, total_distance_miles=300)

        self.assertEqual(len(result["stops"]), 1)
        self.assertEqual(result["total_gallons"], 30)
        self.assertEqual(result["total_cost"], 105)

    def test_no_reachable_station(self):
        stations = [
            station("Station A", 0, 3.00),
            station("Station B", 700, 3.00),
        ]

        with self.assertRaises(ValueError):
            plan_fuel_stops(stations, total_distance_miles=900)
