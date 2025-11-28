"""
Input analysis tools for the Input Interpreter Agent (Stage 1).
"""

from google.adk.tools import Tool
import re


# Physics input parser tool
physics_input_parser = Tool(
    name="parse_physics_input",
    description="""
    Parse and analyze user physics input to extract equations, terms, and context.
    Identifies mathematical expressions, physics terminology, and input type.
    """,
    parameters={
        "type": "object",
        "properties": {
            "user_input": {
                "type": "string",
                "description": "The user's physics input to parse and analyze"
            }
        },
        "required": ["user_input"]
    },
    function=lambda user_input: {
        "input_type": "equation" if any(op in user_input for op in ["=", "+", "-", "*", "/"]) else "concept",
        "extracted_equations": [eq.strip() for eq in re.findall(r'[A-Za-z0-9\s=+\-*/^()√∇∂]+=[A-Za-z0-9\s+\-*/^()√∇∂]+', user_input)],
        "physics_terms": [term for term in ["force", "mass", "energy", "quantum", "wave", "field", "momentum"] if term.lower() in user_input.lower()],
        "mathematical_symbols": list(set(re.findall(r'[=+\-*/^()√∇∂∆]', user_input))),
        "complexity_indicators": len([word for word in user_input.split() if len(word) > 8]),
        "input_length": len(user_input),
        "contains_greek": bool(re.search(r'[α-ωΑ-Ω]', user_input))
    }
)


# Concept categorizer tool
concept_categorizer = Tool(
    name="categorize_physics_concept",
    description="""
    Categorize physics input into domain, subdomain, and complexity level.
    Determines the area of physics and educational approach needed.
    """,
    parameters={
        "type": "object", 
        "properties": {
            "physics_terms": {
                "type": "array",
                "items": {"type": "string"},
                "description": "List of physics terms identified in the input"
            },
            "has_equations": {
                "type": "boolean",
                "description": "Whether the input contains mathematical equations"
            },
            "complexity_score": {
                "type": "number",
                "description": "Complexity score from 1-10"
            }
        },
        "required": ["physics_terms"]
    },
    function=lambda physics_terms, has_equations=False, complexity_score=5: {
        "primary_domain": _determine_domain(physics_terms),
        "subdomain": _determine_subdomain(physics_terms),
        "complexity_level": "advanced" if complexity_score > 7 else "intermediate" if complexity_score > 4 else "basic",
        "educational_level": "graduate" if complexity_score > 8 else "undergraduate" if complexity_score > 5 else "high_school",
        "visualization_priority": ["plot", "animation"] if has_equations else ["diagram", "concept_map"],
        "requires_math": has_equations or any(term in physics_terms for term in ["equation", "formula", "calculate"]),
        "recommended_approach": "mathematical" if has_equations else "conceptual"
    }
)


def _determine_domain(terms):
    """Helper function to determine physics domain from terms."""
    if any(term in ["force", "mass", "acceleration", "momentum"] for term in terms):
        return "classical_mechanics"
    elif any(term in ["quantum", "wave", "particle", "electron"] for term in terms):
        return "quantum_mechanics"
    elif any(term in ["electric", "magnetic", "field", "charge"] for term in terms):
        return "electromagnetism"
    elif any(term in ["heat", "temperature", "entropy", "gas"] for term in terms):
        return "thermodynamics"
    elif any(term in ["light", "photon", "laser", "optics"] for term in terms):
        return "optics"
    else:
        return "general_physics"


def _determine_subdomain(terms):
    """Helper function to determine physics subdomain."""
    domain = _determine_domain(terms)
    subdomains = {
        "classical_mechanics": ["kinematics", "dynamics", "energy", "oscillations"],
        "quantum_mechanics": ["wave_functions", "tunneling", "atoms", "particles"],
        "electromagnetism": ["electric_fields", "magnetic_fields", "waves", "circuits"],
        "thermodynamics": ["heat_transfer", "phase_transitions", "statistical", "engines"],
        "optics": ["geometric", "wave_optics", "interference", "polarization"]
    }
    return subdomains.get(domain, ["general"])[0]