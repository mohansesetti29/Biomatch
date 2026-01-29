from pydantic import BaseModel, field_validator
from typing import Optional
from datetime import datetime
import re

class DNASequenceInput(BaseModel):
    sequence: str

    @field_validator("sequence")
    @classmethod
    def validate_sequence(cls, v: str):
        v = v.upper().strip()
        if not re.fullmatch(r"[ATGC]+", v):
            raise ValueError("Only A, T, G, C allowed")
        if len(v) < 10:
            raise ValueError("Sequence too short")
        return v

class PredictionResponse(BaseModel):
    sequence_length: int
    label: str
    confidence: float
    explanation: Optional[str]
    timestamp: str
