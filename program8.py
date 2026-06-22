# !pip install -q langchain-core cohere
import cohere
from langchain_core.prompts import PromptTemplate

print(
    cohere.Client("YOUR_API_KEY").chat(
        message=PromptTemplate.from_template("{q}")
        .format(q=input("You: "))
    ).text
)
