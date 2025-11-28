"""
AgentRunner class for Physics Analyzer - manages ADK agent execution.
Based on the Brad agent pattern for consistency.
"""

import logging
from typing import Any, Optional
import asyncio

from google.adk import Runner
from google.adk.artifacts import InMemoryArtifactService
from google.adk.memory import InMemoryMemoryService
from google.adk.sessions import InMemorySessionService, Session
from google.genai import types


class AgentRunner:
    """
    AgentRunner for Physics Analyzer with session management.
    Handles the sequential agent pipeline execution.
    """
    
    def __init__(self, agent, app_name: str = "physics_analyzer", user_id: str = "default_user"):
        """
        Initialize the Physics Analyzer AgentRunner.
        
        Args:
            agent: The root Physics Analyzer agent
            app_name: Application name for session management
            user_id: Default user ID
        """
        self.agent = agent
        self.app_name = app_name
        self.default_user_id = user_id
        
        # Initialize session service
        self.session_service = InMemorySessionService()
        
        # Store runners and sessions
        self.runners = {}
        self.sessions = {}
        
        # Setup logging
        self.logger = logging.getLogger(__name__)
        
    async def prepare_session(self, user_id: str, session_id: str = None) -> str:
        """
        Prepare a session for physics analysis.
        
        Args:
            user_id: User identifier
            session_id: Session identifier (auto-generated if None)
            
        Returns:
            str: The session ID that was created/used
        """
        if session_id is None:
            session_id = f"physics_session_{user_id}_{len(self.sessions) + 1}"
        
        session_key = f"{user_id}_{session_id}"
        
        # Check if session already exists
        if session_key in self.sessions:
            self.logger.info(f"Using existing physics analysis session: {session_key}")
            return session_id
        
        try:
            # Create new session
            session = await self.session_service.create_session(
                app_name=self.app_name,
                user_id=user_id,
                session_id=session_id
            )
            
            # Create runner for this session
            runner = Runner(
                agent=self.agent,
                app_name=self.app_name,
                session_service=self.session_service
            )
            
            # Store session and runner
            self.sessions[session_key] = session
            self.runners[session_key] = runner
            
            self.logger.info(f"Physics Analysis session created: App='{self.app_name}', User='{user_id}', Session='{session_id}'")
            return session_id
            
        except Exception as e:
            self.logger.error(f"Failed to create physics analysis session for {user_id}: {e}")
            raise
    
    async def analyze_physics(self, physics_input: str, user_id: str = None, session_id: str = None) -> dict:
        """
        Analyze physics input through the sequential agent pipeline.
        
        Args:
            physics_input: User's physics input (equation, topic, concept)
            user_id: User identifier (uses default if None)
            session_id: Session identifier (auto-generated if None)
        
        Returns:
            dict: Structured physics analysis data
        """
        if user_id is None:
            user_id = self.default_user_id
            
        try:
            # Prepare session
            session_id = await self.prepare_session(user_id, session_id)
            session_key = f"{user_id}_{session_id}"
            
            # Get runner for this session
            runner = self.runners[session_key]
            
            # Create enhanced prompt for physics analysis
            analysis_prompt = f"""
            Analyze this physics input through the 3-stage sequential pipeline:
            
            Input: "{physics_input}"
            
            Please process this through:
            1. Input Interpreter: Understand and categorize the physics input
            2. Knowledge Processor: Apply physics knowledge and generate data
            3. Data Structurer: Format into structured JSON for visualization
            
            The final output should be structured data ready for the MediaGenerator service.
            """
            
            self.logger.info(f"Starting physics analysis for input: {physics_input[:50]}...")
            
            # Run the sequential agent pipeline
            result = await runner.run(
                prompt=analysis_prompt,
                user_id=user_id,
                session_id=session_id
            )
            
            self.logger.info(f"Physics analysis completed successfully")
            
            # Extract the response text
            response_text = result if isinstance(result, str) else str(result)
            
            # Return structured response
            return {
                "status": "success",
                "input": physics_input,
                "analysis_result": response_text,
                "session_id": session_id,
                "user_id": user_id,
                "pipeline_stages": ["input_interpreter", "knowledge_processor", "data_structurer"]
            }
            
        except Exception as e:
            self.logger.error(f"Physics analysis failed: {e}")
            return {
                "status": "error",
                "input": physics_input,
                "error": str(e),
                "session_id": session_id,
                "user_id": user_id
            }
    
    async def get_session_history(self, user_id: str, session_id: str) -> list:
        """
        Get session history for debugging and context.
        
        Args:
            user_id: User identifier
            session_id: Session identifier
            
        Returns:
            list: Session interaction history
        """
        session_key = f"{user_id}_{session_id}"
        
        if session_key not in self.sessions:
            return []
            
        try:
            # Get session from service
            session = self.sessions[session_key]
            # Return basic session info (implement more detailed history if needed)
            return [
                {
                    "session_id": session_id,
                    "user_id": user_id,
                    "app_name": self.app_name,
                    "created": "session_created"  # Add actual timestamp if available
                }
            ]
        except Exception as e:
            self.logger.error(f"Failed to get session history: {e}")
            return []