# Spotter Fuel Route API

Django API that finds the cheapest fuel stops along a US driving route.

The API takes a start and finish location in the USA, gets the driving route,
and plans where to buy fuel so the total fuel cost is as low as possible.
There is also a map page that shows the route and the fuel stops.

## Rules used

- Vehicle maximum range: 500 miles
- Fuel economy: 10 miles per gallon
- Tank capacity: 50 gallons (500 / 10)
- The vehicle starts with an empty tank, so the first fuel purchase is counted
- Fuel prices: from the provided truckstop CSV file
- Routing: OSRM (free routing API)
- One external routing API call per route request

## How it works

1. Start and finish city names are matched with an offline US cities
   dataset (US Census Bureau Gazetteer), so no geocoding API call is needed.
2. The driving route is fetched from OSRM with one API call.
3. Fuel stations are stored in an in-memory grid index. Stations within
   25 miles of the route become candidates, each with a mile marker.
   This corridor search takes about 9 milliseconds.
4. The fuel planner decides how much to buy at each stop. If a cheaper
   station is reachable, it buys only enough fuel to reach it. If not,
   it fills the tank.

## Run locally

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py runserver
```

## API

```text
GET /api/route/?start=Dallas,TX&finish=Chicago,IL
```

Example result: 963.23 miles, 5 fuel stops, 96.32 gallons, $271.50 total,
with `external_api_calls: 1` in the response meta.

Map page:

```text
/map/?start=Dallas,TX&finish=Chicago,IL
```

## Tests

```bash
python manage.py test
```

Test cases cover:

- Cheaper station ahead: buy only enough fuel to reach it
- Expensive station ahead: fill the tank at the cheaper station
- Short route under 500 miles
- No reachable fuel station: return an error

## Assumptions and limitations

- The fuel price CSV has city and state, but no latitude/longitude.
  Station coordinates come from matching city + state with the Census
  Gazetteer file, so a station position is city-level, not exact.
- 6,158 of 6,738 stations (91.4%) matched a city. Unmatched and
  non-US (Canadian) stations are not used.
- Stations within 25 miles of the route are candidates. Extra detour
  distance to reach a station is not added to the route.
- If no station is near the start, the first fuel purchase is priced
  using the first station on the route.

## Data sources

- Fuel prices: provided CSV file
- City coordinates: US Census Bureau Gazetteer 2024 (public domain)
- Routing: OSRM
- Map tiles: Esri World Street Map, map library: Leaflet

## Future improvements

- Use PostGIS for spatial queries in production
- Cache routes so repeat requests need zero external calls
- Improve city name matching (aliases like Saint/St.) to raise match rate