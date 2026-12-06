import csv
import random
from pathlib import Path


def save_data(data, folder_name, file_name):
    folder_path = Path(__file__).resolve().parent / "data" / folder_name
    folder_path.mkdir(parents=True, exist_ok=True) #wenn der Ordner nicht existiert, wird er erstellt

    i = 0
    while (folder_path / f"{file_name}_{i:03d}.csv").exists():
        i += 1

    file_path = folder_path / f"{file_name}_{i:03d}.csv"

    with open(file_path, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(data)

    print(f"Data saved to {file_path}")

def parse_sensor_data(data):
    values = data.split(",")
    measurements = [float(value) for value in values]
    return measurements

def generate_measurement_data(i):
    measurement_data = []
    for _ in range(i):
        measurement_data_string = ",".join(str(random.uniform(-1, 1)) for _ in range(6))
        measurement_data.append(parse_sensor_data(measurement_data_string))
    return measurement_data

def process_data(i, folder_name, file_name):
    measurement_data = generate_measurement_data(i)
    save_data(measurement_data, folder_name, file_name)

def main():
    for i in range(1, 10):
        process_data(50, "none", "gesture")


if __name__ == "__main__":
    main()