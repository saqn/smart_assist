from pydantic import BaseModel

class ReplyRequest(BaseModel):
  raw_reply: str