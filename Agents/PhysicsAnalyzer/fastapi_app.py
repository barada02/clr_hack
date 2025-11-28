"""
FastAPI application for Physics Analyzer service.
Processes physics input through sequential agent pipeline.
"""

import logging
from typing import Optional
import asyncio
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import uvicorn

from agent_runner import AgentRunner
from physics_analyzer.agent import root_agent

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Global agent runner instance
agent_runner: Optional[AgentRunner] = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager for FastAPI startup/shutdown."""
    global agent_runner
    
    # Startup
    logger.info("Starting Physics Analyzer service...")
    try:
        agent_runner = AgentRunner(
            agent=root_agent,
            app_name="physics_analyzer",
            user_id="default_user"
        )
        logger.info("Physics Analyzer agent runner initialized successfully")
    except Exception as e:
        logger.error(f"Failed to initialize Physics Analyzer: {e}")
        raise
    
    yield
    
    # Shutdown
    logger.info("Shutting down Physics Analyzer service...")


# Create FastAPI app
app = FastAPI(
    title="Physics Analyzer Service",
    description="Multi-agent physics analysis service with sequential processing pipeline",
    version="1.0.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Request/Response models
class PhysicsAnalysisRequest(BaseModel):
    physics_input: str = Field(..., description="Physics input (equation, topic, concept)")
    user_id: Optional[str] = Field(None, description="User identifier")
    session_id: Optional[str] = Field(None, description="Session identifier")
    complexity_level: Optional[str] = Field("intermediate", description="Desired complexity level")


class PhysicsAnalysisResponse(BaseModel):
    status: str
    input: str
    analysis_result: str
    session_id: str
    user_id: str
    pipeline_stages: list
    error: Optional[str] = None


class HealthResponse(BaseModel):
    status: str
    service: str
    version: str


# Health check endpoint
@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint for the Physics Analyzer service."""
    return HealthResponse(
        status="healthy",
        service="physics_analyzer",
        version="1.0.0"
    )


# Main physics analysis endpoint
@app.post("/analyze", response_model=PhysicsAnalysisResponse)
async def analyze_physics(request: PhysicsAnalysisRequest):
    """
    Analyze physics input through the sequential agent pipeline.
    
    Processes input through 3 stages:
    1. Input Interpreter: Understand and categorize
    2. Knowledge Processor: Apply physics knowledge  
    3. Data Structurer: Format for visualization
    """
    if not agent_runner:
        raise HTTPException(status_code=503, detail="Physics Analyzer service not available")
    
    if not request.physics_input.strip():
        raise HTTPException(status_code=400, detail="Physics input cannot be empty")
    
    try:
        logger.info(f"Received physics analysis request: {request.physics_input[:100]}...")
        
        # Run physics analysis through sequential pipeline
        result = await agent_runner.analyze_physics(
            physics_input=request.physics_input,
            user_id=request.user_id,
            session_id=request.session_id
        )
        
        logger.info(f"Physics analysis completed with status: {result['status']}")
        
        return PhysicsAnalysisResponse(**result)
        
    except Exception as e:
        logger.error(f"Physics analysis failed: {e}")
        raise HTTPException(status_code=500, detail=f"Physics analysis failed: {str(e)}")


# Session history endpoint
@app.get("/session/{user_id}/{session_id}/history")
async def get_session_history(user_id: str, session_id: str):
    """Get session history for a specific user and session."""
    if not agent_runner:
        raise HTTPException(status_code=503, detail="Physics Analyzer service not available")
    
    try:
        history = await agent_runner.get_session_history(user_id, session_id)
        return {"user_id": user_id, "session_id": session_id, "history": history}
    except Exception as e:
        logger.error(f"Failed to get session history: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to get session history: {str(e)}")


# Example physics inputs endpoint
@app.get("/examples")
async def get_example_inputs():
    """Get example physics inputs for testing."""
    return {
        "equations": [
            "F = ma",
            "E = mc²", 
            "ψ = Ae^(ikx)",
            "F = G(m₁m₂)/r²"
        ],
        "topics": [
            "quantum tunneling",
            "black hole physics",
            "electromagnetic induction",
            "wave interference"
        ],
        "concepts": [
            "conservation of energy",
            "wave-particle duality",
            "photoelectric effect",
            "double-slit experiment"
        ],
        "phenomena": [
            "Doppler shift",
            "nuclear fusion",
            "superconductivity",
            "laser operation"
        ]
    }


# Service info endpoint
@app.get("/info")
async def get_service_info():
    """Get detailed service information."""
    return {
        "service_name": "Physics Analyzer",
        "version": "1.0.0",
        "description": "Multi-agent physics analysis with sequential processing",
        "pipeline_stages": [
            {
                "stage": 1,
                "name": "Input Interpreter",
                "description": "Understands and categorizes physics input"
            },
            {
                "stage": 2, 
                "name": "Knowledge Processor",
                "description": "Applies physics knowledge and generates data"
            },
            {
                "stage": 3,
                "name": "Data Structurer", 
                "description": "Formats output for visualization"
            }
        ],
        "supported_inputs": [
            "Mathematical equations",
            "Physics topics and concepts",
            "Physical phenomena",
            "Mixed conceptual and mathematical content"
        ]
    }


if __name__ == "__main__":
    uvicorn.run(
        "fastapi_app:app",
        host="0.0.0.0",
        port=8080,
        reload=True,
        log_level="info"
    )