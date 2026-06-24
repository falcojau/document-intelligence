from openai import OpenAI
import os
from ..models.schemas import DocumentReceived, ActionPlan
import instructor
from dotenv import load_dotenv

load_dotenv()

client = instructor.from_openai(OpenAI(api_key=os.getenv("OPENAI_API_KEY")))

def run_action_evaluator(document: DocumentReceived) -> ActionPlan:
  response = client.chat.completions.create(
    response_model=ActionPlan,
    model = "gpt-4o-mini",
	  messages = [
      {"role": "system", "content": "You are an action planner. Analyze the text and determine: recommended action, priority items, estimated review time hours and a summary"},
		  {"role": "user", "content": document.text[:3000]}
    ],
    temperature = 0.7,       
	  max_tokens = 500
  )

  return response
