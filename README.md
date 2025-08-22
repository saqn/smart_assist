# Overview
Smart Assist is a conversational AI application designed to assist partner-customer communication by providing relevant information and suggestions based on the context of customer inquiry cases.

### Install dependencies:

    pip install -r requirements.txt

### Start FastAPI server:

    uvicorn app.main:app --reload

### Functional Requirements
- Mix of chinese and german words, should reply in english
- Don't PII(Phone no, email, address, full name, bank address, account no etc.)
- Order no, receipt no, SKU
- Hyperlink not in summary
- No. of char input limit is 80,000 as per Salesforce
- Output limit is 10,000 as per Salesforce
- Max comments is 80 for salesforce for each case
- Having tags for listed categories
- Logging and monitoring(invalid responses)
- Error handling
- Ignore promotions, marketing, sales, etc.
- Flagging partner responses
- Add multi shot examples for prompt with json response

- Tone control of the response -> (formal, empathetic, concise, detailed). Judges will love the flexibility)

### Technical requirements
- Model capacity
- CPU, GPU requirements
- Specific capabilities for specific model
- Purpose of the model
- Automate prompt generation(Conversational bot)
- Guard rails(PII, tone, output chars, temp, top P, number of responses, moderation, validate response with big models etc.)
- Bounded context(should ask about the case and case comments, should not go beyond the case context like list of customer orders, customer details, etc. Should not answer questions like "What is the weather today?")
- Avoid multi shot prompts input from partner