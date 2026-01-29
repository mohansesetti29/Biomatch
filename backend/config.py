import os
from dotenv import load_dotenv

load_dotenv()

MAX_SEQUENCE_LENGTH = 500
NUM_CLASSES = 5
CLASS_LABELS = ["Promoter", "Enhancer", "Coding", "Intron", "Regulatory"]

MODEL_PATH = "model/dna_classifier.h5"
DATABASE_PATH = "storage/predictions.db"

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GROQ_MODEL = "llama-3.1-8b-instant"

API_HOST = "0.0.0.0"
API_PORT = 8000
