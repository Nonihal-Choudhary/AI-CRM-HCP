# AI CRM for Healthcare Professionals

## Overview
AI CRM is a CRM application for Healthcare Professionals (HCPs) built using FastAPI, React, MySQL, LangGraph, and Groq LLM.

## Features

- Add Healthcare Professionals
- Store interaction details
- AI-generated interaction summaries
- AI follow-up recommendations
- LangGraph-based AI Agent
- React Frontend
- MySQL Database

## Tech Stack

### Backend
- FastAPI
- SQLAlchemy
- MySQL
- LangGraph
- Groq LLM

### Frontend
- React
- Bootstrap
- Axios
- Redux Toolkit

## Installation

### Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

## API Endpoints

- POST /hcp/add
- POST /interaction/add
- POST /agent/chat

## AI Features

- AI Summary Generation
- AI Follow-up Recommendation
- Healthcare Interaction Management