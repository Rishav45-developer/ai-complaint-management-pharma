
# AI-Powered Pharmaceutical Complaint Management System

**Intelligent Complaint Intake | AI-Powered Risk Assessment | Quality Management**

A full-stack AI-powered complaint management platform designed for pharmaceutical API and Finished Dosage Form (FDF) manufacturing environments. The system combines intelligent complaint processing, AI-assisted triage, and structured data management to streamline pharmaceutical complaint workflows.

<p align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat&logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React-61DAFB?style=flat&logo=react&logoColor=black)
![Redux](https://img.shields.io/badge/Redux-764ABC?style=flat&logo=redux&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-1C3C3C?style=flat&logo=langgraph&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=flat&logo=langchain&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat&logo=postgresql&logoColor=white)

</p>

---

## Overview

The **AI-Powered Pharmaceutical Complaint Management System** is designed to simplify customer complaint intake, processing, and initial assessment in pharmaceutical manufacturing environments.

Traditional complaint management involves manually reviewing customer complaints, extracting relevant information, evaluating potential quality concerns, and maintaining structured records.

This project integrates Artificial Intelligence and agent-based workflows to help automate these activities.

Built using React, Redux, FastAPI, LangGraph, LangChain, and PostgreSQL, the application provides a modern architecture for intelligent complaint management.

## Key Features

### AI-Powered Complaint Processing
- Analyze customer complaint information using AI.
- Extract relevant details from complaint descriptions.
- Transform unstructured complaint information into structured data.
- Reduce repetitive manual processing.

### Intelligent Complaint Assessment
- AI-assisted complaint evaluation.
- Identify potential product and quality-related concerns.
- Generate structured assessment insights.
- Support quality assurance review workflows.

### LangGraph Agent Workflow
- AI agent orchestration using LangGraph.
- Structured processing workflows.
- Integration with LangChain.
- Extensible AI processing architecture.

### Complaint Management
- Maintain structured complaint records.
- PostgreSQL database integration.
- Persistent application data.
- Organized complaint management workflow.

### Modern Frontend
- React-based user interface.
- Redux state management.
- Interactive application dashboard.
- REST API integration with FastAPI.

## Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| Frontend Library | React.js |
| State Management | Redux |
| AI Agent Framework | LangGraph |
| LLM Integration | LangChain |
| LLM Provider | Groq |
| Database | PostgreSQL |
| API Architecture | REST API |

## System Architecture

The application follows a full-stack architecture where the frontend communicates with the backend through REST APIs.

```text
             ┌──────────────────────────┐
             │      React Frontend      │
             │                          │
             │   User Interface         │
             │   Redux State Management │
             └────────────┬─────────────┘
                          │
                          │ REST API
                          ▼
             ┌──────────────────────────┐
             │      FastAPI Backend     │
             │                          │
             │   API Endpoints          │
             │   Business Logic         │
             │   Request Validation     │
             └────────────┬─────────────┘
                          │
                 ┌────────┴────────┐
                 │                 │
                 ▼                 ▼
       ┌──────────────────┐  ┌──────────────────┐
       │  LangGraph Agent │  │   PostgreSQL     │
       │                  │  │                  │
       │  AI Workflows    │  │  Complaint Data  │
       │  LangChain       │  │  Persistent Data │
       │  Groq LLM        │  │                  │
       └──────────────────┘  └──────────────────┘
```

## How It Works

1. **Complaint Submission:** Users submit complaint information through the React interface.
2. **API Processing:** FastAPI receives and validates incoming requests.
3. **AI Orchestration:** LangGraph coordinates the AI processing workflow.
4. **Information Extraction:** The AI processes complaint information and identifies relevant details.
5. **Complaint Assessment:** AI assists in evaluating complaint-related quality concerns.
6. **Result Generation:** Processed information is returned to the frontend.
7. **Data Persistence:** Application data is stored in PostgreSQL.

## Project Structure

```text
ai-complaint-management-pharma/
│
├── backend/
│   └── FastAPI application and AI processing logic
│
├── frontend/
│   └── React application and Redux state management
│
├── .gitignore
│
└── README.md
```

## Getting Started

Follow these instructions to set up the project locally.

### Prerequisites

Make sure you have installed:

- Python 3.10+
- Node.js and npm
- PostgreSQL
- Git
- Groq API key (if required by the configured AI workflow)

### 1. Clone the Repository

```bash
git clone https://github.com/Rishav45-developer/ai-complaint-management-pharma.git
```

Navigate into the project:

```bash
cd ai-complaint-management-pharma
```

### 2. Backend Setup

Navigate to the backend directory:

```bash
cd backend
```

Create a Python virtual environment:

```bash
python -m venv venv
```

Activate the environment.

**Windows:**

```powershell
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure the required environment variables using the project's environment configuration.

Start the FastAPI application using the actual application entry point:

```bash
uvicorn <module_path>:app --reload
```

Replace `<module_path>` with the Python module containing your FastAPI application.

Access API documentation:

```text
http://127.0.0.1:8000/docs
```

### 3. Frontend Setup

Open a new terminal and navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the frontend using the development command configured in `package.json`:

```bash
npm run dev
```

Open the local URL displayed in your terminal.

## Environment Configuration

Store sensitive credentials in environment variables.

Example configuration:

```env
DATABASE_URL=postgresql://username:password@localhost:5432/database_name

GROQ_API_KEY=your_groq_api_key
```

**Important:**
- Use the exact environment variable names expected by your application.
- Never expose API keys or database credentials.
- Never commit real `.env` files to GitHub.
- Use appropriate database permissions.

## AI Architecture

The project integrates LangGraph and LangChain to build AI-powered complaint processing workflows.

**LangGraph**
- Orchestrates AI processing workflows.
- Organizes tasks into structured execution stages.
- Supports extensible agent-based architecture.

**LangChain**
- Provides language model integration.
- Supports AI application development.
- Helps connect LLM capabilities with application logic.

**Groq**
- Provides access to language models through its API.
- Supports AI-powered complaint processing.

## Future Enhancements

- Advanced complaint analytics and reporting dashboards.
- Duplicate complaint detection.
- Automated root cause analysis (RCA) assistance.
- Corrective and Preventive Action (CAPA) recommendations.
- Advanced document processing and OCR.
- Role-based access control.
- Comprehensive audit trails.
- Automated notifications and escalation workflows.
- Docker-based deployment.
- CI/CD integration and automated testing.

## Important Disclaimer

This project is intended as an AI-assisted complaint management application.

AI-generated information, summaries, and assessments should always be reviewed by qualified pharmaceutical quality professionals before being used for operational or regulatory decisions.

This project should not be considered a validated GMP-compliant or regulatory-approved Quality Management System without appropriate validation, security controls, auditability, and compliance assessments.

## Author

**Rishav Mandal**

Full-Stack Developer | Python | FastAPI | React | AI/ML

- GitHub: [@Rishav45-developer](https://github.com/Rishav45-developer)
- Repository: [AI Complaint Management – Pharma](https://github.com/Rishav45-developer/ai-complaint-management-pharma)

---

<p align="center">
  <strong>Built with Python, FastAPI, React, and AI.</strong>
</p>

<p align="center">
  If you find this project useful, consider giving it a ⭐ on GitHub!
</p>

