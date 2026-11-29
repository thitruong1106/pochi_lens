import os, json, httpx
from pathlib import Path
from prompt import EXTRACTION_PROMPT
from dotenv import load_dotenv

#load our .env file
load_dotenv(Path(__file__).parent / ".env")

def extract_card(title):
    try:
        r = httpx.post( #httpx is the library that sends internet request, post HTTP method for sending data to a server. R holds whatever comes back 
            "https://api.anthropic.com/v1/messages",
            headers={ #The server checks this before it looks at what we request 
                "x-api-key": os.getenv("ANTHROPIC_API_KEY"), #The key 
                "anthropic-version": "2023-06-01", #version 
                "content-type": "application/json", #what format is this written in 
            },
            json={
                "model": "claude-sonnet-4-5", #which model 
                "max_tokens": 1000, #max amount of tokens 
                "messages": [ #user is me 
                    {"role": "user", "content": EXTRACTION_PROMPT + "\n\nTitle: " + title}
                ],
            },
            timeout=30,
        )
        reply = r.json()["content"][0]["text"]
        reply = reply.strip().removeprefix("```json").removesuffix("```").strip()
        return json.loads(reply)
    except json.JSONDecodeError:
        return None
    except Exception as e:
        print(f"Error: {type(e).__name__}: {e}")
        return None