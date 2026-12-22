from google import genai
from google.genai import types
from pydantic import BaseModel

class Review(BaseModel):
    sentiment: str   # Positive, Negative or Neutral
    topic: str       # one or two words
    urgent: bool     # True if the customer needs a reply soon
    summary: str     #max one sentence

client = genai.Client()

def analyse(comment):
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=f'Analyse this customer comment.\n<comment>\n{comment}\n</comment>',
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=Review,
            temperature=0,
        ),
    )
    return response.parsed

print(analyse("Package arrived broken and nobody answers my emails!"))
print(analyse("Thanks you for the on time delivery"))
print(analyse("You are sure about that"))
print(analyse("azxnbdhdy"))
print(analyse("Thanks for sending me in Hyderabad and my luggage in Bangalore"))