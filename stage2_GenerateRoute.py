import math
import pandas as pd
import folium
import csv

def calculate_distance(point1, point2):
    """Calculate Euclidean distance between two points."""
    return math.sqrt((point1['Latitude'] - point2['Latitude']) ** 2 + (point1['Longitude'] - point2['Longitude']) ** 2)

def compute_shortest_route_order(points):
    """
     Given a list of points, return the points reordered into the shortest visiting sequence.
     Uses a greedy nearest-neighbor to build the route.
    """
    n = len(points)
    if n <= 1:
        return points

    route = [points[0]]      # starting from first point
    visited = {0}
    current_idx = 0

    while len(visited) < n:
        min_distance = float('inf')
        nearest_point_idx = -1
        # search among unvisited points
        for j in range(n):
            if j not in visited:
                distance = calculate_distance(points[current_idx], points[j])
                if distance < min_distance:
                    min_distance = distance
                    nearest_point_idx = j
        # mark and append the nearest point
        visited.add(nearest_point_idx)
        route.append(points[nearest_point_idx])
        current_idx = nearest_point_idx

    return route

def generate_route():
    """
    Read point data from 'points.csv', determine the visit sequence using a nearest‐neighbor approach,
    and produce HTML map with numbered markers and a connecting route.
    """
    # Load points.csv and convert into list of dicts
    points_df = pd.read_csv("points.csv")
    city_points = []
    for idx, row in points_df.iterrows():
        city_points.append({
            'Name': row['Name'],
            'Latitude': row['Latitude'],
            'Longitude': row['Longitude']
        })

    # compute the route visiting order
    route = compute_shortest_route_order(city_points)
    ordered_rows = [[pt["Name"], pt["Latitude"], pt["Longitude"]] for pt in route]
    # create order points csv
    with open("ordered_points.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "Latitude", "Longitude"])
        writer.writerows(ordered_rows)
    print("\nOrdered (shortest route) CSV:")
    print("\nName,Latitude,Longitude")
    for name, lat, lon in ordered_rows:
        print(f"{name},{lat},{lon}")

    # create a folium Map centered on the first point
    route_map = folium.Map(location=(route[0]['Latitude'], route[0]['Longitude']))
    # add numbered markers for each point in visit order
    for i, pt in enumerate(route):
        folium.Marker(
            location=(pt['Latitude'], pt['Longitude']),
            popup=(f"Step {i + 1} of {len(route)}<br>"
                    f"{pt['Name']}"),
            tooltip=f"step {i + 1}"
        ).add_to(route_map)
    # draw a line (polyline) connecting the points in order
    folium.PolyLine([(pt['Latitude'], pt['Longitude']) for pt in route],weight=3).add_to(route_map)

    # adjust the map view to include all points
    route_map.fit_bounds([(pt['Latitude'], pt['Longitude']) for pt in route])

    # save map to html
    route_map.save("route.html")
    print("route.html generated successfully! Double-click on route.html to open it and see the ordered route.")

