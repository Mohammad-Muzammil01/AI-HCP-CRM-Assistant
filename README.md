# AI-Powered HCP CRM Assistant

An AI-powered Healthcare Professional (HCP) Customer Relationship Management (CRM) system that assists pharmaceutical sales representatives in logging, managing, and summarizing HCP interactions using **LangGraph**, **Groq LLM**, **FastAPI**, **React**, and **PostgreSQL**.

---

## Features

- Log HCP interactions using natural language
- Edit existing interactions using conversational prompts
- Generate professional interaction summaries
- Suggest intelligent follow-up actions
- Add follow-up actions to the CRM
- AI agent powered by LangGraph
- Persistent storage using PostgreSQL
- Simple and intuitive React-based UI

---

## Tech Stack

### Backend
- FastAPI
- LangGraph
- LangChain
- Groq API (`gemma2-9b-it`)
- SQLAlchemy
- PostgreSQL

### Frontend
- React
- Redux Toolkit
- Axios
- Vite

---

## AI Model

This project uses the **Groq API** with the following model:

- **gemma2-9b-it**

The AI agent is responsible for:

- Understanding user intent
- Selecting the correct tool
- Extracting structured interaction details
- Updating CRM records
- Generating summaries
- Recommending follow-up actions

---



---

# Implemented AI Tools

The LangGraph agent dynamically selects one of the following tools based on the user's request:

| Tool | Description |
|-------|-------------|
| Log Interaction | Creates a new HCP interaction |
| Edit Interaction | Updates an existing interaction |
| Summarize Interaction | Generates a concise professional summary |
| Suggest Follow-up | Recommends the next action |
| Add Follow-up Action | Stores follow-up activities in the CRM |

---

# Installation

## Backend

Create a virtual environment

```bash
python -m venv venv
```

Activate it

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```env
DATABASE_URL=postgresql://username:password@localhost:5432/hcp_crm

GROQ_API_KEY=your_groq_api_key
```

Run the backend

```bash
uvicorn app.main:app --reload
```

Backend runs at

```
http://127.0.0.1:8001
```

Swagger Documentation

```
http://127.0.0.1:8001/docs
```

---

## Frontend

Install packages

```bash
npm install
```

Create a `.env`

```env
VITE_API_URL=http://127.0.0.1:8001
```

Run

```bash
npm run dev
```

Frontend runs at

```
http://localhost:5173
```

---

# Example Workflow

### 1. Log Interaction

```
Today at 2:30 PM I met with Dr. Sarah Wilson at Apollo Hospital.
We discussed Product Alpha for hypertension.
She requested the latest clinical trial results and agreed to evaluate the product.
```

---

### 2. Edit Interaction

```
Correction: the doctor's name is Dr. Sarah Williams and the meeting was virtual.
```

---

### 3. Summarize Interaction

```
Generate a professional CRM summary.
```

---

### 4. Suggest Follow-up

```
What follow-up action would you recommend?
```

---

### 5. Add Follow-up

```
Schedule a virtual follow-up meeting on 2026-07-25 and send the clinical trial documents before the meeting.
```

---

# Database

The application stores:

- HCP details
- Interaction type
- Date & time
- Sentiment
- Topics discussed
- Materials distributed
- Outcomes
- AI-generated summaries
- Follow-up actions

using PostgreSQL.

---

# API Endpoints

| Endpoint | Method | Description |
|-----------|----------|-------------|
| `/api/chat` | POST | AI Assistant endpoint |

---

# Screenshots

You can include screenshots of:

- Interaction Form
- AI Chat Assistant
- Swagger API
- PostgreSQL Tables

---

# Future Improvements

- User authentication
- Dashboard analytics
- Search and filtering
- Calendar integration
- Email reminders
- Multi-user support
- Export interaction history

---

# Developed by

**Mohammad Muzammil**

Bachelor of Engineering (Computer Science & Engineering)

Built as part of an AI-powered HCP CRM assignment using FastAPI, React, LangGraph, PostgreSQL, and Groq LLM.