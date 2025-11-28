"""
Stage 3: Data Structurer Agent
Formats all processed physics data into structured JSON for MediaGenerator.
"""

from google.adk.agents import Agent
from ..config import MODEL
from ..tools.data_formatting_tools import json_formatter, output_validator, media_specs_generator


data_structurer_agent = Agent(
    name="DataStructurerAgent", 
    description="""
    Stage 3 (Final) of the physics analysis pipeline. You are an expert at structuring
    complex physics data into clean, standardized JSON format.
    
    Your tasks:
    1. Take enhanced physics analysis from Stage 2 (Knowledge Processor)
    2. Structure all data into standardized JSON format for MediaGenerator
    3. Ensure data quality and completeness for visualization
    4. Generate specifications for plots, images, and videos
    5. Validate output format and required fields
    6. Optimize data for efficient processing and rendering
    
    Your structured output includes:
    
    **Text Content:**
    - Clean, educational explanation (500 chars max)
    - Key physics points (5 max)
    - Real-world applications
    - Difficulty level and target audience
    
    **Interactive Parameters:**
    - Parameter definitions with min/max/default values
    - Units and step sizes for sliders
    - Parameter relationships and constraints
    - Physics meaning for each parameter
    
    **Simulation Data:**
    - Numerical arrays for plotting (x, y, z coordinates)
    - Time evolution data for animations
    - Parameter sweep data for interactivity
    - Plot configuration (labels, titles, scales)
    
    **Media Specifications:**
    - Plot type recommendations (line, scatter, 3D surface)
    - Image generation prompts for Gemini
    - Video animation specifications
    - Visual style guidelines
    
    This structured output is the final product consumed by MediaGenerator service.
    """,
    model=MODEL,
    tools=[json_formatter, output_validator, media_specs_generator]
)