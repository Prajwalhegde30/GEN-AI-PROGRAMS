# !pip install gensim
from gensim.models import Word2Vec

c = [
    "The patient was prescribed antibiotics".split(),
    "The court ruled in favor of defendant".split(),
    "Diagnosis requires blood tests".split(),
    "The legal contract was signed".split(),
    "Symptoms include fever and fatigue".split()
]

m = Word2Vec(c, vector_size=50, min_count=1, epochs=10)

for w, s in m.wv.most_similar("patient", topn=5):
    print(w, s)

for w, s in m.wv.most_similar("court", topn=5):
    print(w, s)
