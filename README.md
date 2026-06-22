# Generative AI Programs

A collection of 10 Generative AI programs covering word embeddings, vector operations, prompt engineering, text generation, sentiment analysis, text summarization, and Wikipedia data retrieval.

## 🚀 Repository Contents

| Program | File Name | Description | Key Technologies |
| :--- | :--- | :--- | :--- |
| **Program 1** | [`program1.py`](./program1.py) | Word analogy and similarity operations (e.g., `king - man + woman = queen`) using pretrained GloVe embeddings. | `gensim`, GloVe |
| **Program 2** | [`program2.py`](./program2.py) | PCA-based 2D visualization of word embeddings and similarity check. | `gensim`, `scikit-learn`, `matplotlib` |
| **Program 3** | [`program3.py`](./program3.py) | Training a custom Word2Vec model on medical and legal text corpora. | `gensim` (Word2Vec) |
| **Program 4** | [`program4.py`](./program4.py) | Prompt enrichment using GloVe similarity lookup followed by text generation with GPT-2. | `gensim`, `transformers` (GPT-2) |
| **Program 5** | [`program5.py`](./program5.py) | Template-based creative text generation using related words from GloVe. | `gensim`, GloVe |
| **Program 6** | [`program6.py`](./program6.py) | Sentiment analysis on customer feedback reviews. | `transformers` (Pipeline) |
| **Program 7A** | [`program7a.py`](./program7a.py) | Text summarization using BART large CNN tokenizer and model directly. | `transformers` (BART), `torch` |
| **Program 7B** | [`program7b.py`](./program7b.py) | Text summarization using Hugging Face's pipeline API with BART. | `transformers` (Pipeline), `torch` |
| **Program 8** | [`program8.py`](./program8.py) | Chat interaction leveraging Cohere API client with LangChain prompt templates. | `cohere`, `langchain-core` |
| **Program 9** | [`program9.py`](./program9.py) | Fetching Wikipedia page data and parsing structured information into Pydantic models. | `wikipedia-api`, `pydantic` |

---

## 🛠️ Installation & Setup

Before running the programs, you can install the necessary dependencies using `pip`.

```bash
pip install gensim scikit-learn matplotlib transformers torch sentencepiece cohere langchain-core wikipedia-api pydantic
```

*Note: For programs using Hugging Face models, downloading weights might take a few moments on the first run.*

---

## 📝 Running the Programs

To run any program, execute it via the Python CLI:

```bash
python program1.py
```
