import sys
import random
import csv
import osmnx as ox

def write_csv(point_list, filename="points.csv"):
    """
    Write CSV file and print its contents to the console.
    """
    # write header and rows
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "Latitude", "Longitude"])
        writer.writerows(point_list)

    # print to console
    print("\nName,Latitude,Longitude")
    for name, lat, lon in point_list:
        print(f"{name},{lat},{lon}")
    print("points.csv written successfully")


def generate_points(city, x, y, seed):
    # geocode the city center
    center_lat, center_lon = ox.geocode(city)

    # download road network within y km
    graph = ox.graph_from_point((center_lat, center_lon), dist=int(y * 1000),network_type="drive")

    # get all road intersections and points
    all_road_nodes = list(graph.nodes(data=True))
    if len(all_road_nodes) < x:
        print(f"Only {len(all_road_nodes)} road nodes found within {y} km")
        x = len(all_road_nodes)

    # randomly sample x nodes if exist
    if seed is not None:
        random.seed(seed)
    selected_road_nodes = random.sample(all_road_nodes, x)

    # prepare rows for CSV
    point_list = []
    for i, (_, node_data) in enumerate(selected_road_nodes):
        point_name = f"Point_{i + 1:02d}"
        latitude   = round(node_data['y'], 8)
        longitude  = round(node_data['x'], 8)
        point_list.append([point_name, latitude, longitude])

    # write to CSV and print
    write_csv(point_list)

