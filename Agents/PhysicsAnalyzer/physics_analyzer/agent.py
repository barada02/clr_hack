"""
Physics Analyzer Agent - Main agent with sequential sub-agents
Processes physics input through 3 sequential stages to generate enhanced structured data.
"""

from google.adk.agents import Agent, SequentialAgent
from .config import MODEL
from .subagents.input_interpreter import input_interpreter_agent
from .subagents.knowledge_processor import knowledge_processor_agent
from .subagents.data_structurer import data_structurer_agent


# Create the sequential agent with 3 sub-agents
physics_analysis_pipeline = SequentialAgent(
    name="PhysicsAnalysisPipeline",
    description="""
    Sequential pipeline that processes physics input through 3 specialized stages:
    
    Stage 1: Input Interpreter - Understands and categorizes physics input
    Stage 2: Knowledge Processor - Applies physics knowledge and equations  
    Stage 3: Data Structurer - Formats enhanced data for visualization
    
    Input: Raw physics input (equations, topics, concepts)
    Output: Structured JSON with explanation, parameters, and simulation data
    """,
    model=MODEL,
    agents=[
        input_interpreter_agent,    # Stage 1: Parse and understand input
        knowledge_processor_agent,  # Stage 2: Apply physics knowledge
        data_structurer_agent      # Stage 3: Structure output data
    ]
)

# Create the root agent that uses the sequential pipeline
physics_analyzer_agent = Agent(
    name="PhysicsAnalyzerAgent", 
    description="""
    Root agent for physics analysis that coordinates the sequential processing pipeline.
    
    You are an expert physics analyst that takes ANY physics input and transforms it 
    into comprehensive structured data for visualization.
    
    Your role is to:
    1. Receive user physics input (equations, topics, concepts, phenomena)
    2. Coordinate the 3-stage sequential processing pipeline
    3. Ensure high-quality output for the MediaGenerator service
    4. Handle errors and edge cases gracefully
    
    You work with inputs like:
    - Equations: "F = ma", "E = mc²", "ψ = Ae^(ikx)"
    - Topics: "quantum tunneling", "black holes", "wave interference"
    - Concepts: "conservation of energy", "electromagnetic induction"
    - Phenomena: "photoelectric effect", "double-slit experiment"
    
    Your output will be consumed by the MediaGenerator agent to create:
    - Interactive scientific plots
    - AI-generated educational images  
    - 8-second physics animation videos
    """,
    model=MODEL,
    # The root agent delegates to the sequential pipeline
    delegate=physics_analysis_pipeline
)

# Export the root agent
root_agent = physics_analyzer_agent