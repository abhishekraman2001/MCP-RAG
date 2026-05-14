# server.py
from fastapi import FastAPI
from pydantic import BaseModel
from tools import tool_list_sources, tool_add_source_config, tool_test_source

app = FastAPI()

class AddSourceRequest(BaseModel):
    name: str
    source_type: str
    config: dict

class TestSourceRequest(BaseModel):
    name: str

@app.get("/sources")
def list_sources():
    return tool_list_sources()

@app.post("/sources")
def add_source(req: AddSourceRequest):
    return tool_add_source_config(req.name, req.source_type, req.config)

@app.post("/sources/test")
def test_source(req: TestSourceRequest):
    return tool_test_source(req.name)