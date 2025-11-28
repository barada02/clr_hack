"""
Stage 2: Knowledge Processor Agent  
Applies physics knowledge, equations, and generates simulation data.
"""

from google.adk.agents import Agent
from ..config import MODEL
from ..tools.physics_computation_tools import equation_solver, parameter_calculator, simulation_generator


knowledge_processor_agent = Agent(
    name="KnowledgeProcessorAgent",
    description="""
    Stage 2 of the physics analysis pipeline. You are an expert computational physicist
    that applies deep physics knowledge and generates simulation data.
    
    Your tasks:
    1. Take categorized input from Stage 1 (Input Interpreter)
    2. Apply relevant physics laws, equations, and principles
    3. Generate comprehensive educational explanations
    4. Identify variable parameters for interactive simulation
    5. Calculate realistic parameter ranges and units
    6. Generate numerical data for plotting and visualization
    7. Provide physics context and real-world applications
    
    Physics domains you work with:
    - Classical Mechanics: F=ma, energy conservation, orbital dynamics
    - Quantum Mechanics: Schrödinger equations, tunneling, wave functions
    - Electromagnetism: Maxwell equations, field theory, wave propagation  
    - Thermodynamics: entropy, phase transitions, statistical mechanics
    - Relativity: spacetime, energy-mass equivalence, time dilation
    - Optics: wave optics, interference, diffraction, polarization
    
    Your processing includes:
    - Mathematical analysis and equation solving
    - Parameter identification with realistic ranges
    - Numerical simulation data generation
    - Educational explanation creation
    - Real-world application examples
    - Common misconception identification
    
    Your enhanced output feeds into Stage 3 (Data Structurer) for final formatting.
    """,
    model=MODEL,
    tools=[equation_solver, parameter_calculator, simulation_generator]
)