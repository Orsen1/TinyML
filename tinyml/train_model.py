
import numpy as np
import tensorflow as tf

from pathlib import Path
from sklearn.model_selection import train_test_split
from preprocess import load_data, WINDOW_SIZE, NUM_FEATURES, LABELS

MODEL_PATH = Path(__file__).resolve().parent / "models"
NUM_CLASSES = len(LABELS)

EPOCHS = 30
BATCH_SIZE = 16


def create_model(X_train):
    normalization = tf.keras.layers.Normalization(axis=-1)
    normalization.adapt(X_train)
    model = tf.keras.Sequential([
        tf.keras.layers.Input(shape=(WINDOW_SIZE, NUM_FEATURES)),
        normalization,
        tf.keras.layers.Flatten(),
        tf.keras.layers.Dense(32, activation="relu"),
        tf.keras.layers.Dense(16, activation="relu"),
        tf.keras.layers.Dense(NUM_CLASSES, activation="softmax")
    ])
    model.compile(
        optimizer="adam",
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"]
    )

    return model


def train_model():
    X, y = load_data()

    class_counts = np.bincount(y, minlength=NUM_CLASSES)

    for name, label in LABELS.items():
        print(f"{name}: {class_counts[label]} recordings")

    if np.any(class_counts < 10):
        print("Not enough recordings for each class")
        return

    X_train, X_temp, y_train, y_temp = train_test_split(
        X, y,
        test_size=0.4,
        random_state=42,
        stratify=y
    )

    X_val, X_test, y_val, y_test = train_test_split(
        X_temp, y_temp,
        test_size=0.5,
        random_state=42,
        stratify=y_temp
    )

    model = create_model(X_train)

    model.summary()

    model.fit(
        X_train,
        y_train,
        epochs=EPOCHS,
        batch_size=BATCH_SIZE,
        validation_data=(X_val, y_val)
    )

    loss, accuracy = model.evaluate(X_test, y_test)

    print(f"Test loss: {loss:.4f}")
    print(f"Test accuracy: {accuracy * 100:.2f}%")

    MODEL_PATH.mkdir(parents=True, exist_ok=True)

    model.save(MODEL_PATH / "gesture_model.keras")

    print("Model saved successfully")


def main():
    train_model()


if __name__ == "__main__":
    main()
