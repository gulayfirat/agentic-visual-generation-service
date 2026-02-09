# 🤖 Agentic AI Visual Generation Service

This service is an **AI Agent** system built on the **LangGraph** architecture, designed to autonomously orchestrate visual content generation workflows. Unlike traditional linear pipelines, it treats the content creation process as a **"State Machine"**, enabling multi-step, intelligent execution paths.

## 🧠 Agentic Workflow & Architecture

The project implements an "Agentic Pipeline" inspired by **Reasoning and Acting (ReAct)** principles within the modern AI ecosystem. Rather than executing simple API calls, the system analyzes, refines, and then executes tasks based on context.

### ⚙️ State Machine Design (LangGraph)
The workflow is managed through nodes and edges defined on a `StateGraph`:

1.  **Input Analysis & Ingestion:** Raw user data (description, mood, tone, etc.) is asynchronously ingested into the `AgentState`.
2.  **Prompt Refinement Node (The Reasoning Agent):** Utilizing GPT-4o, this node acts as a "Prompt Engineer" to optimize raw input for DALL-E 3, both technically and artistically. The LLM enriches the prompt to maximize visual output quality.
3.  **Visual Generation Node (The Execution Agent):** The refined prompt is dispatched to the DALL-E 3 model via the `AsyncOpenAI` client. Multiple visual variations are generated through parallel processing.
4.  **State Persistence:** Throughout the lifecycle, data is maintained within a centralized `TypedDict`-based state, ensuring end-to-end data integrity.

## 🛠 Tech Stack

* **Orchestration:** LangGraph (State-of-the-art Agentic Framework)
* **LLM & Generative AI:** OpenAI GPT-4o & DALL-E 3
* **API Framework:** FastAPI (Asynchronous Performance)
* **Schema Validation:** Pydantic Models
* **Environment Management:** Dotenv & Python-Decouple

## 📂 Project Structure

```text
├── graph/                  # Core Agent Logic
│   ├── nodes/              # Specialized Worker Nodes
│   │   ├── prompt_fix.py   # Reasoning & Prompt Optimization
│   │   └── image_gen.py    # DALL-E 3 Execution Logic
│   ├── graph.py            # Workflow Orchestration (StateGraph)
│   ├── state.py            # Agent Memory & Data Schema
│   └── node_constants.py   # System Configuration
├── main.py                 # FastAPI Entry Point & Routes
└── requirements.txt        # Enterprise Dependencies
```
## 🚀 Getting Started

1.  **Installation**
```
git clone [https://github.com/gulayfirat/agentic-visual-generation-service.git](https://github.com/gulayfirat/agentic-visual-generation-service.git)
cd agentic-visual-generation-service
pip install -r requirements.txt
```
2.  **Installation**
Create a ```.env``` file and define your OpenAI API key:

```
OPENAI_API_KEY=your_secret_key_here
```
3.  **Running the Service**
```
python main.py
```
Once the service is active, you can test the agent via the Swagger UI at ``` http://localhost:8000/docs```
