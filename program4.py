# !pip install gensim transformers
from gensim.downloader import load
from transformers import pipeline

m = load("glove-wiki-gigaword-50")
p = "lung cancer"

e = " ".join([w for x in p.split() for w, _ in m.most_similar(x, topn=3)])

print("Original Prompt:", p)
print("Enriched Prompt:", e)

g = pipeline("text-generation", model="gpt2")

print("\nPrompt Response:\n", g(p, max_length=100)[0]['generated_text'])
print("\nEnriched Prompt Response:\n", g(e, max_length=100)[0]['generated_text'])
