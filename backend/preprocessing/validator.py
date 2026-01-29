import re

class DNAValidator:
    @staticmethod
    def validate(sequence: str):
        sequence = sequence.upper().strip()
        if not re.fullmatch(r"[ATGC]+", sequence):
            return False, "Invalid DNA characters"
        return True, "Valid"

    @staticmethod
    def clean(sequence: str):
        return sequence.upper().strip()
