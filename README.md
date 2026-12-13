# AI-Powered Pharmaceutical Complaint Management System

\<p align="center">
&#x20; \<strong>Intelligent Complaint Intake · AI-Powered Risk Assessment · Quality Management\</strong>
\</p>

\<p align="center">
&#x20; An AI-driven complaint management platform designed for pharmaceutical manufacturing (API & FDF), automating complaint analysis, information extraction, risk assessment, and quality management workflows.
\</p>

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white](https://img.shields.io/badge/Python-3776AB?style=flat\&logo=python\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/FastAPI-009688?style=flat&logo=fastapi&logoColor=white](https://img.shields.io/badge/FastAPI-009688?style=flat\&logo=fastapi\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/React-61DAFB?style=flat&logo=react&logoColor=black](https://img.shields.io/badge/React-61DAFB?style=flat\&logo=react\&logoColor=black)" />
&#x20; \<img src="[https://img.shields.io/badge/Redux-764ABC?style=flat&logo=redux&logoColor=white](https://img.shields.io/badge/Redux-764ABC?style=flat\&logo=redux\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/LangGraph-1C3C3C?style=flat&logo=langgraph&logoColor=white](https://img.shields.io/badge/LangGraph-1C3C3C?style=flat\&logo=langgraph\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/LangChain-1C3C3C?style=flat&logo=langchain&logoColor=white](https://img.shields.io/badge/LangChain-1C3C3C?style=flat\&logo=langchain\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/PostgreSQL-4169E1?style=flat&logo=postgresql&logoColor=white](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat\&logo=postgresql\&logoColor=white)" />
\</p>

---

## Overview

**AI-Powered Pharmaceutical Complaint Management System** is a full-stack application designed to simplify and improve customer complaint management in pharmaceutical manufacturing environments.

Traditional complaint management involves manually reviewing customer emails, documents, and complaint descriptions, extracting relevant information, evaluating potential risks, and maintaining quality records.

This platform introduces an AI-powered workflow that helps automate these activities using Large Language Models (LLMs) and agent-based orchestration.

The system combines a modern React frontend, a FastAPI backend, LangGraph-based AI workflows, and PostgreSQL database persistence to provide an intelligent complaint management experience.

## Key Features

### AI-Powered Complaint Processing

- Automatically analyze customer complaint descriptions.
- Extract relevant information from unstructured complaint data.
- Convert complaint information into structured records.
- Reduce repetitive manual data-entry work.

### Intelligent Risk Assessment

- AI-assisted complaint risk evaluation.
- Identify potential quality and product-related concerns.
- Generate structured assessment insights.
- Support quality assurance teams during complaint review.

### LangGraph Agent Workflow

- Orchestrate AI processing through structured agent workflows.
- Separate processing tasks into manageable stages.
- Maintain a more organized and extensible AI architecture.
- Integrate language model capabilities into complaint processing.

### Complaint Management

- Maintain structured pharmaceutical complaint records.
- Store complaint information in PostgreSQL.
- Support complaint review and management workflows.
- Maintain persistent application data.

### Modern Frontend

- React-based user interface.
- Redux for centralized application state management.
- Interactive complaint management experience.
- Integration with FastAPI backend services.

## Technology Stack

| Layer              | Technologies    |
| ------------------ | --------------- |
| Backend            | Python, FastAPI |
| Frontend           | React.js        |
| State Management   | Redux           |
| AI Agent Framework | LangGraph       |
| LLM Integration    | LangChain       |
| Database           | PostgreSQL      |
| API Communication  | REST APIs       |

## System Architecture

The application follows a full-stack architecture in which the frontend communicates with the backend through REST APIs.

```text
             ┌──────────────────────────┐
             │       React Frontend     │
             │                          │
             │  Complaint Management UI │
             │  Redux State Management  │
             └────────────┬─────────────┘
                          │
                          │ REST API
                          ▼
             ┌──────────────────────────┐
             │       FastAPI Backend    │
             │                          │
             │  API Endpoints           │
             │  Business Logic          │
             │  Request Validation      │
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
       │  LLM Processing  │  │                  │
       └──────────────────┘  └──────────────────┘
```

## How It Works

The application follows a structured complaint processing workflow:

1. **Complaint Submission:** The user provides customer complaint information through the React interface.
2. **API Processing:** FastAPI receives and validates the incoming request.
3. **AI Orchestration:** LangGraph coordinates the AI processing workflow.
4. **Information Extraction:** The AI processes complaint information and identifies relevant structured details.
5. **Risk Evaluation:** The AI assists in evaluating complaint-related risks.
6. **Result Generation:** Processed information is returned to the frontend.
7. **Data Persistence:** Complaint records are stored in PostgreSQL.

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

Make sure you have the following installed:

- Python 3.10+
- Node.js and npm
- PostgreSQL
- Git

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

Install the dependencies:

```bash
pip install -r requirements.txt
```

Configure your environment variables using the project's environment example file, if provided.

Start the FastAPI application using its configured entry point:

```bash
uvicorn app.main:app --reload
```

The command above assumes the application entry point is `app/main.py`. Adjust it if your backend uses a different entry point.

Once running, access the interactive API documentation at:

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

Start the development server:

```bash
npm run dev
```

Open the local frontend URL displayed in your terminal.

> **Note:** Configure the frontend API base URL to point to your running FastAPI backend.

## Environment Configuration

Keep sensitive credentials in environment variables rather than hardcoding them into the source code.

Typical configuration values may include:

```env
DATABASE_URL=postgresql://username:password@localhost:5432/database_name

GROQ_API_KEY=your_groq_api_key
```

Use the actual variable names expected by your backend configuration. Never commit real API keys, database passwords, or other secrets to GitHub.

## AI Architecture

The project uses LangGraph and LangChain to integrate AI capabilities into the complaint management workflow.

**LangGraph** provides structured orchestration of AI tasks, while **LangChain** supports language model integration and related AI components.

This separation makes it easier to organize processing stages, maintain application logic, and extend the AI workflow as the project evolves.

## Future Enhancements

Potential improvements for future versions include:

- Advanced complaint analytics and dashboards.
- Improved duplicate complaint detection.
- Automated root cause analysis (RCA).
- Corrective and Preventive Action (CAPA) recommendations.
- Document intelligence and advanced OCR integration.
- Role-based access control.
- Comprehensive audit trails.
- Notification and escalation workflows.
- Docker-based deployment.
- Automated testing and CI/CD integration.

## Important Disclaimer

This project is intended as an AI-assisted complaint management application.

AI-generated extraction, summaries, and risk assessments should be reviewed and validated by qualified pharmaceutical quality professionals before being used for operational or regulatory decisions.

This software should not be considered a validated GMP-compliant or regulatory-approved Quality Management System without the necessary validation, security controls, auditability, and compliance assessments.

## Author

**Rishav Mandal**

Full-Stack Developer | Python | FastAPI | React | AI/ML

- GitHub: [@Rishav45-developer](https://github.com/Rishav45-developer)
- Project Repository: [AI Complaint Management – Pharma](https://github.com/Rishav45-developer/ai-complaint-management-pharma)

---

\<p align="center">   \<strong>Built with Python, React, FastAPI and AI.\</strong> \</p>

\<p align="center">   If you find this project interesting, consider giving it a ⭐ on GitHub! \</p>
