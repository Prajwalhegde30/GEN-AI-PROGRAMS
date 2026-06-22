# !pip install gensim
from gensim.downloader import load
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt

m = load("glove-wiki-gigaword-50")
w = ['football', 'basketball', 'soccer', 'tennis', 'cricket']

e = PCA(2).fit_transform([m[i] for i in w])

for i, j in enumerate(w):
    plt.scatter(e[i, 0], e[i, 1])
    plt.text(e[i, 0], e[i, 1], j)

plt.show()

for x, s in m.most_similar('sports', topn=5):
    print(x, s)
