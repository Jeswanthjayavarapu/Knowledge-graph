from dotenv import load_dotenv
load_dotenv()

from openai import OpenAI
import os
import json

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def extract_entities(text):
    prompt = f"""
Extract structured entities from this invoice/receipt OCR text.

Return only valid JSON. No markdown.

JSON format:
{{
  "document_type": "",
  "vendor": "",
  "date": "",
  "invoice_number": "",
  "items": [],
  "tax": "",
  "total": "",
  "relationships": [
    {{
      "source": "",
      "target": "",
      "relation": ""
    }}
  ]
}}

OCR text:
{text}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    output = response.choices[0].message.content
    return json.loads(output)
