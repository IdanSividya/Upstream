***City Road Rally***

A Dockerized Python tool that:

Generates points.csv: road snapped random points around a given city.

Computes ordered_points.csv: the shortest visiting order using a greedy nearest-neighbor.

Produces route.html: an interactive map showing the route. Double-click to open (no server required).

Open cmd/terminal:

1. **Build Image**

Run once in project root:

docker compose build


2. **Run**
Pattern(change parameters if you want): 

docker compose run --rm city_road_rally --city "Hanoi" --x 10 --y 5

3. **Output:**
After running, check your project folder for:

points.csv
ordered_points.csv
route.html

Double-click **route.html** to view the map.








