from typing import Optional
from config import GROQ_API_KEY, GROQ_MODEL

class GroqExplainer:
    def __init__(self):
        self.client = None

        if GROQ_API_KEY:
            try:
                from groq import Groq
                self.client = Groq(api_key=GROQ_API_KEY)
            except Exception as e:
                print(f"[Groq disabled] {e}")
                self.client = None

    def explain(self, label: str, confidence: float) -> str:
        if not self.client:
            return f"Predicted {label} with confidence {confidence:.2f}"

        prompt = (
            f"Explain a DNA classification result.\n"
            f"Label: {label}\n"
            f"Confidence: {confidence:.0%}\n"
            f"Keep it short and scientific."
        )

        try:
            res = self.client.chat.completions.create(
                model=GROQ_MODEL,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=120,
                temperature=0.3
            )
            return res.choices[0].message.content
        except Exception as e:
            return f"Predicted {label} with confidence {confidence:.2f}"
