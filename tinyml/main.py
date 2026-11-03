import random

def main():
    measurement_data = []
    for _ in range(10):
        measurement_data.append(generate_measurement_data())
    for index, data in enumerate(measurement_data, start=1):
        print(f"Measurement {index}:")
        print_sensor_data(*data)

def generate_measurement_data():
    random_data = [random.uniform(-1, 1) for _ in range(6)]
    return random_data

def print_sensor_data(ax, ay, az, gx, gy, gz):
    print("Sensor Data:")
    print(f"ax: {ax}, ay: {ay}, az: {az}, gx: {gx}, gy: {gy}, gz: {gz}")
    print()

if __name__ == "__main__":
    main()