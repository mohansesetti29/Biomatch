import numpy as np

class DNAEncoder:
    MAP = {"A":[1,0,0,0],"T":[0,1,0,0],"G":[0,0,1,0],"C":[0,0,0,1]}

    def __init__(self, max_length=500):
        self.max_length = max_length

    def encode(self, seq: str):
        arr = np.zeros((self.max_length,4), dtype=np.float32)
        for i,c in enumerate(seq[:self.max_length]):
            arr[i] = self.MAP[c]
        return arr
