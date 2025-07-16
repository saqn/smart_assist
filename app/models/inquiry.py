from pydantic import BaseModel

class InquiryRequest(BaseModel):
  conversation: str
