# Physics Analyzer Service

Multi-agent physics analysis service using Google Agent Development Kit (ADK). Processes physics input through a 3-stage sequential pipeline to generate structured data for visualization.

## Architecture

```
Root Agent → Sequential Agent Pipeline:
├── Stage 1: Input Interpreter (understands physics input)
├── Stage 2: Knowledge Processor (applies physics knowledge)  
└── Stage 3: Data Structurer (formats for visualization)
```

## Features

- **Multi-Input Support**: Handles equations, topics, concepts, and phenomena
- **Sequential Processing**: 3-stage pipeline for comprehensive analysis
- **Structured Output**: JSON format ready for MediaGenerator service
- **Session Management**: Persistent sessions for context
- **RESTful API**: Clean endpoints for integration

## Input Examples

### Equations
- `F = ma`
- `E = mc²` 
- `ψ = Ae^(ikx)`

### Topics  
- `quantum tunneling`
- `black hole physics`
- `electromagnetic induction`

### Concepts
- `conservation of energy`
- `wave-particle duality`
- `photoelectric effect`

## API Endpoints

### POST /analyze
Analyze physics input through sequential pipeline.

**Request:**
```json
{
  "physics_input": "quantum tunneling",
  "user_id": "user123",
  "complexity_level": "intermediate"
}
```

**Response:**
```json
{
  "status": "success",
  "analysis_result": "structured physics data...",
  "session_id": "physics_session_user123_1",
  "pipeline_stages": ["input_interpreter", "knowledge_processor", "data_structurer"]
}
```

### GET /health
Service health check.

### GET /examples  
Get example physics inputs for testing.

### GET /info
Detailed service information.

## Development

### Local Setup
```bash
# Install dependencies
pip install -r requirements.txt

# Set environment variables
cp .env.example .env
# Edit .env with your values

# Run service
python fastapi_app.py
```

### Docker
```bash
# Build image
docker build -t physics-analyzer .

# Run container
docker run -p 8080:8080 physics-analyzer
```

### Cloud Run Deployment
```bash
# Build and deploy
gcloud run deploy physics-analyzer \
  --source . \
  --region us-central1 \
  --allow-unauthenticated
```

## Agent Pipeline Details

### Stage 1: Input Interpreter
- Parses and categorizes physics input
- Identifies equations, terms, and complexity
- Determines physics domain and educational level

### Stage 2: Knowledge Processor  
- Applies physics laws and equations
- Generates educational explanations
- Calculates parameter ranges and simulation data

### Stage 3: Data Structurer
- Formats all data into structured JSON
- Validates output completeness
- Generates specifications for visualization

## Output Structure

The service outputs structured data including:
- **Text Content**: Educational explanations and key points
- **Interactive Parameters**: Slider controls with ranges and units  
- **Simulation Data**: Numerical arrays for plotting
- **Media Specifications**: Instructions for visualization generation

This structured output is consumed by the MediaGenerator service to create interactive plots, AI-generated images, and educational videos.

## Integration

The Physics Analyzer integrates with:
- **MediaGenerator Service**: Consumes structured physics data
- **Frontend UI**: Receives user input and displays results
- **Pub/Sub**: Optional message queue for async processing
- **Cloud Storage**: For caching and temporary data

## Monitoring

Service includes:
- Health check endpoints
- Structured logging
- Session tracking
- Error handling and reporting