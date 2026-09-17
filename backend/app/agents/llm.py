
import json
import re
from langchain_groq import ChatGroq
from app.core.config import get_settings

settings = get_settings()


def get_triage_llm(temperature: float = 0.1) -> ChatGroq:
    """Fast, cheap model used for classification / completeness / summary."""
    return ChatGroq(
        api_key=settings.GROQ_API_KEY,
        model=settings.GROQ_TRIAGE_MODEL,   
        temperature=temperature,
    )


def get_reasoning_llm(temperature: float = 0.2) -> ChatGroq:
    """Heavier model reserved for harder tasks e.g. root-cause suggestion."""
    return ChatGroq(
        api_key=settings.GROQ_API_KEY,
        model=settings.GROQ_REASONING_MODEL,  
        temperature=temperature,
    )


def extract_json(text: str) -> dict:
    
    fenced = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.DOTALL)
    candidate = fenced.group(1) if fenced else text

    try:
        return json.loads(candidate)
    except json.JSONDecodeError:
        pass

    # Last resort: grab the first {...} block in the text
    brace_match = re.search(r"\{.*\}", text, re.DOTALL)
    if brace_match:
        try:
            return json.loads(brace_match.group(0))
        except json.JSONDecodeError:
            pass

    raise ValueError(f"Could not parse JSON from LLM response: {text[:200]}")