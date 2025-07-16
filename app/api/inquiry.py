from app.models.inquiry import InquiryRequest
from app.models.replyRequest import ReplyRequest
from app.services.analyzer import analyze_conversation
from app.services.copilot import smart_copilot
from app.services.polisher import polish_partner_reply
from fastapi import APIRouter, UploadFile, File, HTTPException

router = APIRouter()

@router.post("/analyze-inquiry")
def analyze_inquiry(req: InquiryRequest):
  if not req.conversation:
    raise HTTPException(status_code=400, detail="Empty conversation")

  result = analyze_conversation(req.conversation)
  return {"result": result}

@router.post("/v2/analyze-inquiry")
def analyze_with_copilot(req: InquiryRequest):
  result = smart_copilot(req.conversation)
  if not result["intent"]:
    result = smart_copilot(req.conversation)
  return {"result": result}

@router.post("/v2/analyze-inquiry-file")
async def analyze_from_file(file: UploadFile = File(...)):
  if not file.filename.endswith(".txt"):
    raise HTTPException(status_code=400, detail="Only .txt files are supported")

  content = await file.read()
  convo = content.decode("utf-8")
  result = smart_copilot(convo)
  return {"result": result}

@router.post("/polish-reply")
def polish_reply(req: ReplyRequest):
  result = polish_partner_reply(req.raw_reply)
  return {"result": result}

