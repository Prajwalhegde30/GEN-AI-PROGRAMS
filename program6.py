# !pip install transformers
from transformers import pipeline

s = pipeline("sentiment-analysis")

f = [
    "The product is amazing! I love it!",
    "Terrible service, I am very disappointed.",
    "This is a great experience, I will buy again.",
    "Worst purchase I’ve ever made. Completely dissatisfied.",
    "I'm happy with the quality, but the delivery was delayed."
]

for i in f:
    r = s(i)[0]
    print("Feedback:", i)
    print("Sentiment:", r['label'], "(Confidence:", round(r['score'], 2), ")\n")
