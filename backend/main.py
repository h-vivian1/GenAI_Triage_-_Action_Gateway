import os
import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(
    title="GenAI Triage System",
    description="REST API that uses LLMs to preprocess, classify, and structure unstructured text.",
    version="1.0.0"
)

class TriageRequest(BaseModel):
    raw_text: str = Field(..., example="I need help with my bill, it's too high and I want to cancel my subscription!")
    groq_api_key: Optional[str] = Field(None, example="gsk_...")

class TriageResponse(BaseModel):
    category: str
    sentiment: str
    urgency: str
    extracted_entities: List[str]
    suggested_routing: str

@app.post("/api/v1/analyze", response_model=TriageResponse)
async def analyze_text(request: TriageRequest):
    """
    Analyzes raw text and returns a structured JSON response with category, sentiment, urgency, entities, and routing.
    """
    api_key = request.groq_api_key or os.environ.get("GROQ_API_KEY")
    if not api_key:
        raise HTTPException(
            status_code=401,
            detail="Groq API key is missing. Please provide a valid Groq API key."
        )
    
    # Initialize the OpenAI client pointing to Groq's API dynamically
    client = OpenAI(
        api_key=api_key,
        base_url="https://api.groq.com/openai/v1",
    )

    prompt = f"""
    You are an AI data pre-processor. Analyze the following text and extract the required information.
    Return ONLY a valid JSON object with the following keys and no other text:
    - "category": The general category (e.g., billing, tech_support, sales, general).
    - "sentiment": The sentiment of the text (positive, neutral, negative).
    - "urgency": The urgency level (low, medium, high).
    - "extracted_entities": A list of strings containing any names, dates, or product mentions found.
    - "suggested_routing": The department that should handle this (e.g., Billing Department, Technical Support, Sales Team, Customer Service).
    
    Text to analyze:
    "{request.raw_text}"
    """
    
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant", 
            messages=[
                {"role": "system", "content": "You are a helpful assistant that outputs only JSON. Do not include markdown blocks like ```json."},
                {"role": "user", "content": prompt}
            ],
            response_format={"type": "json_object"}
        )
        
        result_text = response.choices[0].message.content
        result_json = json.loads(result_text)
        
        return TriageResponse(**result_json)
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

