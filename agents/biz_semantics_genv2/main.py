import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, Dict, Any
import traceback


from google.adk import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

from agent import root_agent

app = FastAPI(title="Business Semantics Gen V2 API")

# Initialize ADK components
session_service = InMemorySessionService()
runner = Runner(
    agent=root_agent,
    app_name="biz_semantics_genv2",
    session_service=session_service
)

class AnalyzeRequest(BaseModel):
    # Free-form user message, e.g.:
    # "Analyze assets/ford_credit_financials.ttl with schema assets/ford_credit_output.json"
    query: str
    # Optional: allow passing extra kwargs if you later want, e.g. temperature, etc.
    params: Optional[Dict[str, Any]] = None


@app.post("/analyze")
async def analyze(request: AnalyzeRequest):
    """
    Call the existing root_agent exactly as in your current (non-HTTP) usage.
    """
    try:
        # Create a session for this request
        session = await session_service.create_session(
            app_name="biz_semantics_genv2",
            user_id="api_user",
        )
        
        # Create the message content
        message = types.Content(
            role="user", 
            parts=[types.Part(text=request.query)]
        )
        
        # Collect the response
        response_text = ""
        async for event in runner.run_async(
            user_id=session.user_id,
            session_id=session.id,
            new_message=message
        ):
            if event.content and event.content.parts:
                for part in event.content.parts:
                    if hasattr(part, 'text') and part.text:
                        response_text += part.text
        
        return {"output": response_text}
    except Exception as e:
        # Log the full traceback for debugging
        error_details = traceback.format_exc()
        print(f"Error in /analyze endpoint:\n{error_details}")
        raise HTTPException(
            status_code=500,
            detail=f"Error processing analysis: {str(e)}\n\nFull traceback:\n{error_details}"
        )
