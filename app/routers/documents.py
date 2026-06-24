import asyncio
import time
from datetime import datetime
import uuid
from fastapi import APIRouter, HTTPException, UploadFile
from ..services import document_parser, orchestrator
from ..services.action_evaluator_openai import run_action_evaluator
from ..services.extractor_anthropic import run_data_extractor
from ..services.risk_analyzer import run_risk_analyzer
from ..models.schemas import DocumentReceived, FileType, AnalysisResponse


router = APIRouter()

@router.post("/analyze", response_model=AnalysisResponse)
async def analyze_document(file: UploadFile):

  try:

    start = time.time()

    file_bytes = await file.read()   # Lee los bytes

    text_received = document_parser.extract_text(file_bytes, file.filename)      # extrae el texto

    received_file_type = FileType.PDF if file.filename.endswith(".pdf") else FileType.DOCX      # detecta el FileType
    
    document = DocumentReceived(
      text=text_received,
      file_name=file.filename,
      file_type=received_file_type,
      char_count=len(text_received)
    )

    orchestrator_response = orchestrator.run_orchestrator(document)

    extractor, risks, action = await asyncio.gather(
      asyncio.to_thread(run_data_extractor, document, orchestrator_response),
      asyncio.to_thread(run_risk_analyzer, document),
      asyncio.to_thread(run_action_evaluator, document)
  )

    processing_time_seconds = time.time() - start

    return AnalysisResponse(      # devuelve el schema
      document_id= str(uuid.uuid4()),
      processed_at= datetime.now(),
      processing_time_seconds= processing_time_seconds,
      document=document,
      orchestrator=orchestrator_response,
      extracted_data=extractor,
      risk_analysis=risks,
      action_plan=action
    )
  
  except Exception as e:
    raise HTTPException(status_code=500, detail=str(e))