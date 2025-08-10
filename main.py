from fastapi import FastAPI
from pydantic import BaseModel
from agent.router_agent import route_query

app = FastAPI()

class QueryRequest(BaseModel):
  query: str


@app.post('/ask')
def ask(request: QueryRequest):
  answer = route_query(request.query)
  return { "answer": answer }

@app.get('/')
def root():
  return {"message": "MCP server is running"}
