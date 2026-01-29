import numpy as np
from tensorflow.keras.models import load_model
from preprocessing.encoder import DNAEncoder
from config import *

class DNAPredictor:
    def __init__(self):
        self.model = load_model(MODEL_PATH)
        self.encoder = DNAEncoder(MAX_SEQUENCE_LENGTH)

    def predict(self, seq: str):
        x = np.expand_dims(self.encoder.encode(seq), axis=0)
        probs = self.model.predict(x)[0]
        idx = probs.argmax()
        return CLASS_LABELS[idx], float(probs[idx])
