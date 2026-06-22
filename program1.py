# !pip install gensim
from gensim.downloader import load

model = load("glove-wiki-gigaword-50")

res = model.most_similar(positive=['king', 'woman'], negative=['man'], topn=1)
print("king - man + woman =", res[0][0], "| similarity:", res[0][1])

res = model.most_similar(positive=['paris', 'italy'], negative=['france'], topn=1)
print("paris - france + italy =", res[0][0], "| similarity:", res[0][1])

print("\nTop similar words to 'programming':")
for w, s in model.most_similar('programming', topn=5):
    print(w, s)
