from tensorflow.keras import layers, models

def build_model(max_len, num_classes):
    model = models.Sequential([
        layers.Conv1D(64, 8, activation="relu", input_shape=(max_len,4)),
        layers.MaxPooling1D(2),
        layers.Conv1D(128, 6, activation="relu"),
        layers.MaxPooling1D(2),
        layers.LSTM(64),
        layers.Dense(64, activation="relu"),
        layers.Dense(num_classes, activation="softmax")
    ])
    model.compile(
        optimizer="adam",
        loss="categorical_crossentropy",
        metrics=["accuracy"]
    )
    return model
