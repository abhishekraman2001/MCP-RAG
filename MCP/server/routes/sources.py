from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import sqlite3

from server.services.source_service import add_source, list_sources
from server.services.test_service import test_source

router = APIRouter()


class Source(BaseModel):
    name: str
    type: str
    config: dict


@router.get("/sources")
def get_sources():
    return list_sources()


@router.post("/sources")
def create_source(source: Source):
    try:
        source_id = add_source(source.model_dump())
        return {"message": "added", "id": source_id}
    except sqlite3.IntegrityError:
        raise HTTPException(status_code=400, detail="Source name already exists")


@router.post("/sources/{source_id}/test")
def test(source_id: int):
    return test_source(source_id)
