from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database.database import engine, Base

from models.hcp import HCP
from models.interaction import Interaction

from routes.hcp_routes import router as hcp_router
from routes.interaction_routes import router as interaction_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI CRM HCP API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(hcp_router)
app.include_router(interaction_router)

@app.get("/")
def home():
    return {
        "status": "success",
        "message": "AI CRM Backend is Running 🚀"
    }

##

from agent.crm_agent import crm_agent
from pydantic import BaseModel


class ChatRequest(BaseModel):
    message: str


@app.post("/agent/chat")
def chat(request: ChatRequest):

    result = crm_agent.invoke(
        {
            "user_input": request.message,
            "tool": "",
            "output": ""
        }
    )

    return result


##

from pydantic import BaseModel
from agent.crm_agent import crm_agent


class ChatRequest(BaseModel):
    message: str


@app.post("/agent/chat")
def chat(request: ChatRequest):

    output = crm_agent.invoke(
        {
            "user_input": request.message,
            "action": "",
            "result": ""
        }
    )

    return output