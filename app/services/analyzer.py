import requests
import json
import re

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "mistral"  # you can switch to "mistral:instruct" or "codellama:instruct" if needed


def extract_json_from_stream(response) -> dict:
  """
  Stream the Ollama response and extract a valid JSON object.
  """
  full_text = ""

  for line in response.iter_lines():
    if line:
      try:
        chunk = json.loads(line.decode("utf-8"))
        full_text += chunk.get("response", "")
      except Exception:
        continue

  # Extract only JSON part
  match = re.search(r"\{.*\}", full_text, re.DOTALL)
  if match:
    try:
      return json.loads(match.group())
    except json.JSONDecodeError as e:
      print("⚠️ JSON parsing error:", e)
      print("⚠️ Raw text matched:", match.group())
  else:
    print("⚠️ No JSON found in Ollama response:", full_text)

  # Fallback
  return {
    "summary": "",
    "tone": "",
    "tags": [],
    "suggested_reply": ""
  }


def analyze_conversation(convo: str) -> dict:
  """
  Sends the customer conversation to Ollama (Mistral) and returns structured analysis.
  """
  prompt = f"""
You are an AI assistant for analyzing customer service conversations.

Based on the conversation below, generate a JSON object with:
- "summary": A short summary of the customer issue.
- "tone": Emotional tone of the customer in 2–4 words.
- "tags": A list of short issue-related tags (e.g., "Refund Request", "Damaged Product").
- "suggested_reply": A professional reply message.

Respond ONLY with a single JSON object, and make sure each field is properly separated.

Conversation:
{convo}
"""

  try:
    response = requests.post(
      OLLAMA_URL,
      json={
        "model": MODEL_NAME,
        "prompt": prompt,
        "temperature": 0.2
      },
      stream=True,
      timeout=120
    )

    return extract_json_from_stream(response)

  except requests.exceptions.RequestException as e:
    print("❌ Failed to connect to Ollama:", e)
    return {
      "summary": "",
      "tone": "",
      "tags": [],
      "suggested_reply": ""
    }
