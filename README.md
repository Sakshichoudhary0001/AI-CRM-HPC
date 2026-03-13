# AI-First CRM - HCP Module

An AI-powered Customer Relationship Management system for Healthcare Professional (HCP) engagement, designed for life science field representatives. This module features a **Log Interaction Screen** that supports both structured form input and conversational AI chat, powered by LangGraph agents and Groq LLMs.

![Tech Stack](https://img.shields.io/badge/React-18-blue) ![Tech Stack](https://img.shields.io/badge/FastAPI-Python-green) ![Tech Stack](https://img.shields.io/badge/LangGraph-AI-purple) ![Tech Stack](https://img.shields.io/badge/Groq-LLM-orange)

---

## Features

### Dual Input Modes
- **Structured Form**: Traditional form-based interaction logging with fields for interaction type, date, duration, location, notes, samples, and materials
- **AI Chat Interface**: Conversational interface where users can describe interactions naturally, and the AI extracts and logs the relevant data

### LangGraph AI Agent
The system uses a LangGraph-based agent that processes user messages and routes them to appropriate tools based on intent detection:
- Automatic intent classification from natural language
- Context-aware tool selection and execution
- Conversation history management
- Intelligent response generation

### AI-Powered Features
- **Automatic Summarization**: LLM generates concise summaries from raw notes
- **Sentiment Analysis**: Detects interaction sentiment (positive/neutral/negative) with confidence scores
- **Entity Extraction**: Identifies key topics, products discussed, and action items
- **Follow-up Suggestions**: AI recommends appropriate follow-up actions

---

## Tech Stack

| Layer | Technology |
|-------|------------|
| **Frontend** | React 18, Redux Toolkit, Axios |
| **Backend** | Python 3.11+, FastAPI, SQLAlchemy |
| **AI Framework** | LangGraph |
| **LLM Provider** | Groq (gemma2-9b-it, llama-3.3-70b-versatile) |
| **Database** | PostgreSQL |
| **Font** | Google Inter |

---

## Project Structure

```
AI-CRM-HCP/
├── backend/
│   ├── app/
│   │   ├── agent/
│   │   │   ├── graph.py          # LangGraph workflow definition
│   │   │   ├── state.py          # Agent state schema & intents
│   │   │   └── tools/            # 6 agent tools
│   │   │       ├── log_interaction.py
│   │   │       ├── edit_interaction.py
│   │   │       ├── get_hcp_profile.py
│   │   │       ├── schedule_followup.py
│   │   │       ├── search_products.py
│   │   │       └── analyze_sentiment.py
│   │   ├── models/               # SQLAlchemy models
│   │   ├── routers/              # FastAPI endpoints
│   │   ├── schemas/              # Pydantic schemas
│   │   ├── services/
│   │   │   └── llm_service.py    # Groq LLM integration
│   │   ├── config.py
│   │   ├── database.py
│   │   └── main.py
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── ChatInterface.jsx
│   │   │   ├── HCPSelector.jsx
│   │   │   ├── InteractionModeToggle.jsx
│   │   │   └── StructuredForm.jsx
│   │   ├── pages/
│   │   │   └── LogInteractionScreen.jsx
│   │   ├── services/
│   │   │   └── api.js
│   │   ├── store/
│   │   │   ├── index.js
│   │   │   └── slices/
│   │   │       ├── agentSlice.js
│   │   │       ├── hcpSlice.js
│   │   │       └── interactionSlice.js
│   │   ├── App.jsx
│   │   └── index.js
│   └── package.json
└── README.md
```

---

## LangGraph Agent Architecture

### Agent Workflow
```
┌──────────────┐     ┌─────────────────┐     ┌──────────────┐
│ Process Input│────▶│ Determine Intent│────▶│ Execute Tool │
└──────────────┘     └─────────────────┘     └──────────────┘
                              │                      │
                              │ (no tool needed)     │
                              ▼                      ▼
                     ┌─────────────────────────────────────┐
                     │         Generate Response           │
                     └─────────────────────────────────────┘
                                       │
                                       ▼
                                     [END]
```

### Agent Tools (6 Total)

| Tool | Description | LLM Usage |
|------|-------------|-----------|
| **1. log_interaction** | Creates new interaction records from natural language input | Uses LLM for entity extraction from raw notes |
| **2. edit_interaction** | Modifies existing interaction data | LLM interprets edit requests |
| **3. get_hcp_profile** | Retrieves HCP information and interaction history | - |
| **4. schedule_followup** | Creates follow-up tasks with dates | LLM parses date references |
| **5. search_products** | Searches product database | - |
| **6. analyze_sentiment** | Analyzes text sentiment using LLM | Full LLM inference |

### Intent Detection
The agent detects user intent from keywords:
- **log_interaction**: "log", "record", "save", "met with", "spoke to"
- **edit_interaction**: "edit", "update", "change", "modify"
- **get_hcp_profile**: "profile", "info about", "tell me about"
- **schedule_followup**: "schedule", "follow up", "remind", "book"
- **search_products**: "product", "drug", "medication"
- **analyze_sentiment**: "sentiment", "how did it go", "feeling"

---

## Setup Instructions

### Prerequisites
- Python 3.11+
- Node.js 18+
- PostgreSQL 14+
- Groq API Key (https://console.groq.com)

### Backend Setup

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate
# Activate (Linux/Mac)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
copy .env.example .env  # Windows
# cp .env.example .env  # Linux/Mac

# Edit .env with your credentials
# GROQ_API_KEY=your_api_key_here
# DATABASE_URL=postgresql://user:pass@localhost:5432/crm_hcp

# Create PostgreSQL database
# CREATE DATABASE crm_hcp;

# Run server
uvicorn app.main:app --reload --port 8000
```

### Frontend Setup

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Start development server
npm start
```

The application will be available at:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

---

## API Endpoints

### HCP Management
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/hcps` | List all HCPs (with search) |
| GET | `/api/hcps/{id}` | Get HCP by ID |
| POST | `/api/hcps` | Create new HCP |
| PUT | `/api/hcps/{id}` | Update HCP |
| DELETE | `/api/hcps/{id}` | Delete HCP |

### Interaction Management
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/interactions` | List interactions |
| POST | `/api/interactions` | Create interaction |
| POST | `/api/interactions/{id}/enrich` | AI enrich interaction |

### AI Agent
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/agent/chat` | Send message to AI agent |
| POST | `/api/agent/process` | Process text (enrich/analyze/summarize) |

---

## Environment Variables

```env
# Database
DATABASE_URL=postgresql://user:password@localhost:5432/crm_hcp

# Groq LLM
GROQ_API_KEY=your_groq_api_key_here
PRIMARY_LLM_MODEL=gemma2-9b-it
FALLBACK_LLM_MODEL=llama-3.3-70b-versatile

# CORS
CORS_ORIGINS=http://localhost:3000
```

---

## Usage Examples

### Structured Form Mode
1. Search and select an HCP from the dropdown
2. Fill in interaction details (type, date, duration, location)
3. Enter notes about the interaction
4. Optionally add samples provided and materials shared
5. Click "Log Interaction" to save

### AI Chat Mode
Example prompts:
- *"Log a 30-minute call with Dr. Smith about our cardiac medication. She was very interested in the clinical trial results."*
- *"I met with Dr. Johnson yesterday at Boston General. We discussed the new diabetes drug for 45 minutes. She requested samples."*
- *"Schedule a follow-up with Dr. Williams next Tuesday"*
- *"What products do we have for cardiology?"*

The AI will:
1. Extract entities (HCP, duration, products, sentiment)
2. Call appropriate tools
3. Confirm the logged interaction

---

## Database Schema

### HCPs Table
- id, first_name, last_name, title, specialty, institution, email, phone, preferences, notes

### Interactions Table
- id, hcp_id, interaction_type, interaction_date, duration_minutes, location, raw_notes, summary, sentiment, sentiment_score, key_topics, products_discussed, action_items, samples_provided, materials_shared

### FollowUps Table
- id, hcp_id, interaction_id, followup_type, scheduled_date, status, priority, notes

### Products Table
- id, name, generic_name, category, therapeutic_area, description, indications, key_messages

---

## LLM Integration Details

### Groq Configuration
- **Primary Model**: `gemma2-9b-it` - Fast, efficient for most tasks
- **Fallback Model**: `llama-3.3-70b-versatile` - Higher capability for complex tasks

### LLM Functions
1. **Interaction Enrichment**: Generates summary, extracts topics, analyzes sentiment
2. **Sentiment Analysis**: Returns sentiment label and confidence score
3. **Text Summarization**: Creates concise summaries from verbose notes
4. **Response Generation**: Contextual assistant responses

---

## License

MIT License
