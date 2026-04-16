from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os
from agent import creer_agent

app = FastAPI(title="API Agent Financier")

# L'agent est initialisé une fois
agent = None

@app.on_event("startup")
async def startup_event():
    global agent
    agent = creer_agent()

class QueryRequest(BaseModel):
    query: str

class QueryResponse(BaseModel):
    response: str

@app.post("/api/agent/query", response_model=QueryResponse)
async def ask_agent(request: QueryRequest):
    try:
        if agent is None:
            raise HTTPException(status_code=500, detail="Agent non initialisé")
        
        result = agent.invoke({"input": request.query})
        return QueryResponse(response=result.get("output", ""))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

