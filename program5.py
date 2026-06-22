# !pip install gensim
import random
import gensim.downloader as api

m = api.load("glove-wiki-gigaword-100")

def p(w):
    if w not in m.key_to_index:
        return f"No similar words found for '{w}'."

    s = random.sample([x for x, _ in m.most_similar(w)], 5)

    return (
        f"In a world defined by {w}, people found themselves "
        f"surrounded by concepts like {s}. "
        f"These ideas shaped the way they thought, acted, and dreamed. "
        f"Every step forward reflected the essence of '{w}'."
    )

print(p("freedom"))
