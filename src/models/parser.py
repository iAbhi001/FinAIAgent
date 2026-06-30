import json
from google import genai
from google.genai import types
from pydantic import BaseModel
from config.settings import settings
from src.models.prompts import FOOTNOTE_EXTRACTION_PROMPT

class FootnoteAnalysisSchema(BaseModel):
    litigation_risk_level: str
    contingent_liabilities_extracted: bool
    summary_findings: str

def parse_unstructured_disclosure(ticker: str, text_chunk: str) -> FootnoteAnalysisSchema:
    client = genai.Client(api_key=settings.GEMINI_API_KEY)
    
    formatted_prompt = FOOTNOTE_EXTRACTION_PROMPT.format(ticker=ticker)
    
    response = client.models.generate_content(
        model=settings.LLM_MODEL,
        contents=[formatted_prompt, text_chunk],
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=FootnoteAnalysisSchema,
            temperature=0.1
        )
    )
    
    return FootnoteAnalysisSchema.model_validate_json(response.text)