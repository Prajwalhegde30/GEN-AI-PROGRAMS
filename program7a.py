# !pip install transformers torch sentencepiece
from transformers import BartTokenizer, BartForConditionalGeneration

t = BartTokenizer.from_pretrained("facebook/bart-large-cnn")
m = BartForConditionalGeneration.from_pretrained("facebook/bart-large-cnn")

txt = """Artificial Intelligence (AI) is a rapidly advancing field that aims to create machines capable of human-like thinking. AI is used in healthcare, finance, and transportation. Machine learning enables computers to learn from data. Deep learning helps neural networks recognize patterns."""

i = t(txt, max_length=1024, truncation=True, return_tensors="pt")

s = m.generate(
    i.input_ids,
    max_length=130,
    min_length=50,
    num_beams=4,
    early_stopping=True
)

print("Original Text:\n", txt)
print("\nSummarized Text:\n")
print(t.decode(s[0], skip_special_tokens=True))
