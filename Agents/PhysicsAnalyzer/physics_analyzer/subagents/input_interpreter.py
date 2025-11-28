"""
Stage 1: Input Interpreter Agent
Understands and categorizes physics input from the user.
"""

from google.adk.agents import Agent
from ..config import MODEL
from ..tools.input_analysis_tools import physics_input_parser, concept_categorizer


input_interpreter_agent = Agent(
    name="InputInterpreterAgent",
    description="""
    Stage 1 of the physics analysis pipeline. You are an expert at understanding 
    and categorizing ANY type of physics input.
    
    Your tasks:
    1. Parse the user's physics input (equation, topic, concept, or phenomenon)
    2. Identify the physics domain (mechanics, quantum, electromagnetism, etc.)
    3. Determine the complexity level and educational approach needed
    4. Extract any explicit equations or mathematical expressions
    5. Identify key physics terms and concepts mentioned
    
    Input examples you handle:
    - Equations: "F = ma", "E = ½mv²", "∇ × B = μ₀J"
    - Topics: "quantum tunneling", "black hole physics", "wave interference"
    - Concepts: "conservation of energy", "wave-particle duality"
    - Phenomena: "photoelectric effect", "Doppler shift", "nuclear decay"
    - Mixed: "Explain how E=mc² relates to nuclear fusion"
    
    Your output provides:
    - Categorized physics domain and subdomain
    - Complexity assessment (basic/intermediate/advanced)
    - Extracted equations and mathematical expressions
    - Key physics concepts identified
    - Recommended visualization approaches
    - Educational level suggestions
    
    Pass this structured understanding to the Knowledge Processor for detailed analysis.
    """,
    model=MODEL,
    tools=[physics_input_parser, concept_categorizer]
)