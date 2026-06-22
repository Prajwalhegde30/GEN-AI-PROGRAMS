# !pip install -q wikipedia-api pydantic
from pydantic import BaseModel
import wikipediaapi

class Info(BaseModel):
    name: str
    founder: str
    founded: str
    branches: str
    employees: str
    summary: str

wiki = wikipediaapi.Wikipedia(user_agent="app", language="en")

def g(c, k):
    return next((x.strip() for x in c.splitlines() if k in x.lower()), "Not available")

def fetch(n):
    p = wiki.page(n)

    if not p.exists():
        raise ValueError("Page not found")

    c = p.text

    return Info(
        name=n,
        founder=g(c, "founder"),
        founded=g(c, "founded"),
        branches=g(c, "branch"),
        employees=g(c, "employee"),
        summary="\n".join(c.splitlines()[:4])
    )

print(fetch("PESITM").model_dump_json(indent=4))
