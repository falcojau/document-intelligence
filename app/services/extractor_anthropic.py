from anthropic import Anthropic
import os
from ..models.schemas import DocumentReceived, ContractData, InvoiceData, CVData, DocumentType, OrchestratorResult
import instructor
from dotenv import load_dotenv

load_dotenv()

client = instructor.from_anthropic(Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY")))

SYSTEM_PROMPT = "You are a data extractor. Extract all relevant structured information from the document."

def run_data_extractor(document: DocumentReceived, orchestrator: OrchestratorResult):

  schema_map = {
        DocumentType.CONTRACT: ContractData,
        DocumentType.INVOICE:  InvoiceData,
        DocumentType.CV:       CVData,
        DocumentType.RESUME:   CVData,
    }
  
  schema = schema_map.get(orchestrator.document_type, ContractData)

  response = client.messages.create(
    response_model=schema,
    model = "claude-haiku-4-5",
	  messages = [
		  {"role": "user", "content": document.text[:3000]}
    ],
    system = SYSTEM_PROMPT,       
	  max_tokens = 500
  )

  return response
