import json
import requests
import re

def smart_copilot(convo: str) -> dict:
  prompt = f"""
You are a smart GenAI assistant helping support partners handle customer conversations.

Analyze the following customer conversation and return a well-formatted JSON with these keys:

- "intent": A short phrase describing what the customer wants (e.g., "Requesting refund for damaged item")
- "issue_stage": At what stage is this issue? (e.g., "Initial complaint", "Follow-up", "Post-resolution dissatisfaction")
- "customer_expectation": What outcome is the customer clearly asking for? (e.g., "Full refund by Friday", "Apology and better packaging", "Fast resolution")
- "tone": A concise emotional tone analysis (e.g., "Frustrated but polite", "Very angry and threatening escalation", "Disappointed but calm")
- "recommended_action": What the partner should do next (e.g., "Escalate to Level 2", "Issue refund", "Ask for more photos")
- "internal_notes": Notes for internal use (e.g., "Customer had prior bad experience", "Second complaint in 1 week", "Unhappy with previous response")
- "escalation_risk": One of [Low, Medium, High] based on the customer's language
- "suggested_reply": A professionally worded, empathetic response to send to the customer

Formatting rules for "suggested_reply":
- Begin with "Hi,"
- End with a line break followed by "Regards,"
- Do not wrap the final output in quotes or add extra formatting
- Return only the final reply
- Keep the message under 500 characters, without randomly cutting content

Respond ONLY with a valid JSON object. No bullet points. No extra explanation.

Conversation:
{convo}
"""

  response = requests.post(
    "http://localhost:11434/api/generate",
    json={"model": "mistral", "prompt": prompt, "temperature": 0.1},
    stream=True,
    timeout=120
  )

  full_text = ""
  for line in response.iter_lines():
    if line:
      try:
        chunk = json.loads(line.decode("utf-8"))
        full_text += chunk.get("response", "")
      except json.JSONDecodeError:
        continue

  # Attempt to extract JSON using regex if needed
  try:
    return json.loads(full_text)
  except json.JSONDecodeError:
    match = re.search(r"{.*}", full_text, re.DOTALL)
    if match:
      try:
        return json.loads(match.group())
      except json.JSONDecodeError:
        pass

  print("⚠️ Failed to parse response. Raw output:\n", full_text)
  return {
    "intent": "",
    "issue_stage": "",
    "customer_expectation": "",
    "tone": "",
    "recommended_action": "",
    "internal_notes": "",
    "escalation_risk": "",
    "suggested_reply": ""
  }
