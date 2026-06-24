from openai import OpenAI
import os
from ..models.schemas import DocumentReceived, OrchestratorResult
import instructor
from dotenv import load_dotenv

load_dotenv()

client = instructor.from_openai(OpenAI(api_key=os.getenv("OPENAI_API_KEY")))

def run_orchestrator(document: DocumentReceived) -> OrchestratorResult:
  response = client.chat.completions.create(
    response_model=OrchestratorResult,
    model = "gpt-4o-mini",
	  messages = [
      {"role": "system", "content": "You are a document classifier. Analyze the text and determine: document type, language, complexity on a scale of 1 to 10, which agents to activate (extractor, risk_analyzer, action_evaluator), and your reasoning."},
		  {"role": "user", "content": document.text[:3000]}
    ],
    temperature = 0.7,       
	  max_tokens = 500
  )

  return response