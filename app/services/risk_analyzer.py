from openai import OpenAI
import os
from dotenv import load_dotenv
from ..models.schemas import DocumentReceived, RiskAnalysis
import instructor

load_dotenv()

client = instructor.from_openai(OpenAI(api_key=os.getenv("OPENAI_API_KEY")))

def run_risk_analyzer(document: DocumentReceived) -> RiskAnalysis:
  response = client.chat.completions.create(
    response_model=RiskAnalysis,
    model = "gpt-4o-mini",    # llama3.1
	  messages = [
      {"role": "system", 
       "content": "You are a risk analyzer. Respond with flat string arrays only. risk_factors must be a list of plain strings like ['factor 1', 'factor 2']. missing_clauses must be a list of plain strings like ['clause 1', 'clause 2']. Never use objects or nested structures."},
		  {"role": "user", "content": document.text[:3000]}
    ],
    temperature = 0.7,       
	  max_tokens = 500
  )

  return response