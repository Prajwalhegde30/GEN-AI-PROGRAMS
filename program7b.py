# !pip install transformers torch sentencepiece
from transformers import pipeline

summarizer = pipeline(
    "summarization",
    model="facebook/bart-large-cnn"
)

def sum_text(text):
    summary = summarizer(
        text,
        max_length=130,
        min_length=50,
        do_sample=False
    )
    return summary[0]["summary_text"]

long_text = """
Artificial Intelligence (AI) is a rapidly advancing field that aims to create machines capable of human-like thinking.
AI is used in healthcare, finance, and transportation.
Machine learning enables computers to learn from data.
Deep learning helps neural networks recognize patterns.
"""

summary = sum_text(long_text)

print("Original Text:\n", long_text)
print("\nSummarized Text:\n", summary)
