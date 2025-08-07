import os
import requests
import json
from app.schemas.schema import promptschema
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "llama3-8b-8192"

def answer(data: promptschema):
    messages = [
        {
            "role": "system",
            "content": (
                "You are a backend expert generating MongoDB collection descriptions."
                "Given a schema and prompt, return a JSON object in the following format — with field types,"
                "descriptions, indexed flags, enums, and enums_detailed if needed.\n\n"
                "STRICTLY output valid raw JSON. Do not use markdown or surround the response with triple backticks."
            )
        },
        {
            "role": "user",
            "content": f"""
Use the following user prompt and MongoDB schema to generate a detailed collection structure in JSON.

Prompt:
{data.prompt_text}

Schema:
{json.dumps(data.schema, indent=2)}

Output Format Example:
{{
  "collectionName": {{
    "description": "Brief explanation of what this collection stores.",
    "fields": {{
      "_id": {{"type": "ObjectId", "description": "Primary identifier.", "indexed": true }},
      "fieldName": {{"type": "String", "description": "What this field means", "indexed": false }},
      ...
    }},
    "enums": {{
      "enumField": ["OPTION1", "OPTION2"]
    }},
    "enums_detailed": {{
      "enumField_detailed": {{
        "OPTION1": "Explanation of option 1",
        "OPTION2": "Explanation of option 2"
      }}
    }}
  }}
}}

STRICT RULES:
- Only return valid JSON
- Don’t wrap in markdown or backticks
- All field types must use MongoDB-style types (String, Number, ObjectId, Boolean, DateTime, Integer)
- Include 'indexed': true/false
"""
        }
    ]

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    body = {
        "model": GROQ_MODEL,
        "messages": messages,
        "temperature": 0.2
    }

    response = requests.post(GROQ_API_URL, headers=headers, json=body)

    if response.status_code == 200:
        try:
            result = response.json()
            raw_output = result["choices"][0]["message"]["content"]
            structured_output = json.loads(raw_output)
            return structured_output
        except Exception as e:
            return {
                "error": "Failed to parse model output as JSON",
                "raw_output": raw_output,
                "exception": str(e)
            }
    else:
        return {
            "error": response.status_code,
            "message": response.text
        }
