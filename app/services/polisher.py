import requests
import json
import re

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "mistral"  # or codellama:instruct if preferred

def polish_partner_reply(raw_reply: str) -> str:
  prompt = f"""
You are an AI assistant that improves customer service replies.

If any part of the conversation contains non-English text (e.g., Chinese, German), translate it to English before analysis. Always respond in English only.
After translation, rewrite the message to:
Take the following message written by a partner and rewrite it to:
- Fix spelling and grammar
- Block or remove any inappropriate or spam-like words
- Keep the message under 500 characters, without randomly cutting content
- Preserve meaning and tone
- Make it concise, professional, and neutral
- Use formal and respectful language to maintain atmost professionalism
- Avoid slang or overly casual phrases like babysitters/bad tone

Formatting rules:
- Begin with "Hi,"
- End with a line break followed by "Regards,"
- Do not wrap the final output in quotes or add extra formatting
- Return only the final reply

Original message:
\"\"\"
{raw_reply}
\"\"\"
"""


  try:
    response = requests.post(
      OLLAMA_URL,
      json={
        "model": MODEL_NAME,
        "prompt": prompt,
        "temperature": 0.2,
        "num_predict": 400
      },
      stream=True,
      timeout=60
    )

    full_text = ""
    for line in response.iter_lines():
      if line:
        try:
          chunk = json.loads(line.decode("utf-8"))
          full_text += chunk.get("response", "")
        except Exception:
          continue

    return full_text.strip()

  except requests.exceptions.RequestException as e:
    print("❌ Error while polishing reply:", e)
    return ""
