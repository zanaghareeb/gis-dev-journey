# Day 1 - Basic GIS-style script

# Generate fake coordinates
coordinates = []

for i in range(100):
    lat = 41.8 + i * 0.01
    lon = -87.6 - i * 0.01
    coordinates.append((lat, lon))

# Print results
for coord in coordinates:
    print(f"Latitude: {coord[0]}, Longitude: {coord[1]}")

    import csv

with open('coordinates.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['id', 'latitude', 'longitude'])

    for i, coord in enumerate(coordinates):
        writer.writerow([i, coord[0], coord[1]])