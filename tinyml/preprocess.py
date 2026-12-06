import numpy as np
from pathlib import Path

DATA_PATH = Path(__file__).parent / "data"

WINDOW_SIZE = 50
NUM_FEATURES = 6

LABELS = {"left": 0, "right": 1, "rotate_cw": 2, "rotate_ccw": 3, "none": 4}

def preprocess_data(data):
    return np.array(data)

def load_data():
    X = []
    y = []

    for folder_name, label in LABELS.items():
        folder_path = DATA_PATH / folder_name

        for file_path in sorted(folder_path.glob("*.csv")):
            measurements = np.loadtxt(
                file_path,
                delimiter=",",
                dtype=np.float32,
                ndmin=2
            )

            if measurements.shape != (WINDOW_SIZE, NUM_FEATURES):
                print(f"Invalid shape: {file_path}")
                continue
            X.append(measurements)
            y.append(label)
    if not X:
        raise ValueError("No valid recordings found")
    X = np.array(X, dtype=np.float32)
    y = np.array(y, dtype=np.int32)
    return X, y

def main():
    X, y = load_data()

    print("X shape:", X.shape)
    print("y shape:", y.shape)
    print("Labels:", y)


if __name__ == "__main__":
    main()