# Spotter Fuel Route API

Django API that finds the cheapest fuel stops along a US driving route.

The API takes a start and finish location in the USA, gets the driving route,
and plans where to buy fuel so the total fuel cost is as low as possible.

## Rules used

- Vehicle maximum range: 500 miles
- Fuel economy: 10 miles per gallon
- Fuel prices: from the provided truckstop CSV file
- Routing: OSRM (free routing API)
- Goal: one external routing API call per route request

## Status

Work in progress.

- [x] Django project setup
- [ ] Load and clean fuel price CSV
- [ ] Add city coordinates for fuel stations
- [ ] Get route from OSRM
- [ ] Find fuel stations near the route
- [ ] Cheapest fuel stop calculation
- [ ] API endpoint
- [ ] Map page
- [ ] Tests

## Run locally

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py runserver
```

## Planned API

```text
GET /api/route/?start=Dallas,TX&finish=Chicago,IL
```

Example response will be added after the endpoint is ready.

## Notes

The fuel price CSV has city and state, but no latitude/longitude.
So station locations will be matched with an offline US cities dataset.
This also helps keep external API calls low.