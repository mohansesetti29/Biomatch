import sys
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

import numpy as np
from tensorflow.keras.utils import to_categorical
from preprocessing.encoder import DNAEncoder
from cnn_rnn import build_model
from config import *

def random_seq(n):
    return "".join(np.random.choice(list("ATGC"), n))

def main():
    encoder = DNAEncoder(MAX_SEQUENCE_LENGTH)
    X, y = [], []

    for i in range(1000):
        seq = random_seq(200)
        X.append(encoder.encode(seq))
        y.append(i % NUM_CLASSES)

    X = np.array(X)
    y = to_categorical(y, NUM_CLASSES)

    model = build_model(MAX_SEQUENCE_LENGTH, NUM_CLASSES)
    model.fit(X, y, epochs=5, batch_size=32)

    os.makedirs("model", exist_ok=True)
    model.save(MODEL_PATH)

if __name__ == "__main__":
    main()
