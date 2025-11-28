"""
Configuration for Physics Analyzer agents.
"""

import os
from google.genai import types

# Model configuration for physics analysis
MODEL = types.Model(
    model_name="gemini-1.5-flash",  # Fast model for real-time analysis
    generation_config=types.GenerationConfig(
        temperature=0.1,  # Low temperature for consistent physics analysis
        max_output_tokens=1024,
        top_p=0.8,
        top_k=40
    )
)

# Physics analysis configuration
ANALYSIS_CONFIG = {
    "supported_domains": [
        "classical_mechanics",
        "quantum_mechanics", 
        "electromagnetism",
        "thermodynamics",
        "relativity",
        "optics",
        "atomic_physics"
    ],
    "complexity_levels": ["basic", "intermediate", "advanced"],
    "max_parameters": 5,  # Maximum interactive parameters to extract
    "simulation_points": 100  # Data points for plotting
}

# Output structure configuration
OUTPUT_CONFIG = {
    "explanation_max_length": 500,  # Characters
    "key_points_max": 5,
    "parameters_max": 5,
    "plot_data_points": 100
}