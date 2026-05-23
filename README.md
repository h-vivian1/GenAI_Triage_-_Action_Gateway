# GenAI Triage & Action Gateway

## Business Value
In modern businesses, manually reading, classifying, and routing customer emails, support tickets, or internal requests is a major bottleneck. The **GenAI Triage & Action Gateway** solves this problem by acting as an intelligent, automated pre-processor. 

Whenever unstructured text enters the system, this gateway uses a Large Language Model (LLM) to instantly extract structured entities, determine sentiment and urgency, categorize the request, and suggest optimal routing. This drastically reduces response times, minimizes human error, and allows the workforce to focus on resolving issues rather than triaging them.

This architecture is plug-and-play and ready to be integrated with workflow automation tools like **n8n**, Zapier, or directly into a CRM using webhooks.

## Tech Stack
- **FastAPI**: A modern, highly performant web framework for building the REST API motor.
- **Python 3.11**: The core programming language.
- **Groq API / LLM (Llama-3.1)**: The intelligence layer responsible for feature extraction and data structuring.
- **Streamlit**: Used to quickly build an interactive, professional frontend demonstration.
- **Docker & Docker Compose**: Containerization for seamless deployment, ensuring the "it works on my machine" problem is eliminated.

## Features
- **REST API Endpoint (`/api/v1/analyze`)**: Accepts raw text and returns a validated JSON structure.
- **Pydantic Validation**: Ensures data integrity and correct type casting.
- **Frontend Dashboard**: A clean UI to demonstrate the API capabilities with Bring-Your-Own-Key (BYOK) support.

## How to Run the Project

### Prerequisites
- Docker and Docker Compose installed on your machine.
- An active API Key from Groq.

### Step-by-Step Instructions

1. **Clone the Repository**
   Ensure you are in the project root directory.

2. **Configure Environment Variables (Optional)**
   If you want to configure a default server-side key, copy `.env.example` to `.env` (or create a `.env` file) and fill it in:
   ```env
   GROQ_API_KEY=your_api_key_here
   ```
   *Note: If no server-side key is set, the frontend UI will prompt you to enter your API key in the sidebar configuration.*

3. **Build and Run with Docker Compose**
   Execute the following command in your terminal to build the images and start the containers:
   ```bash
   docker compose up --build
   ```

4. **Access the Applications**
   - **Frontend (Streamlit UI):** Open your browser and navigate to `http://localhost:8501`
   - **Backend API Docs (Swagger UI):** Navigate to `http://localhost:8000/docs` to test the API directly.

## Extensibility
This project is built to scale. You can easily modify the prompt in `backend/main.py` to extract different entities or adapt it for a specific industry (e.g., healthcare, legal, e-commerce). The JSON output is fully prepared to be consumed by any modern webhook listener.

