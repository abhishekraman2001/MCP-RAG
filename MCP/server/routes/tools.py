from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/tools")


# -------- Web Search --------
class WebSearchRequest(BaseModel):
    query: str


@router.post("/web_search")
def web_search(req: WebSearchRequest):
    return {
        "query": req.query,
        "results": [
            {
                "title": "MCP Introduction",
                "url": "https://example.com/mcp",
                "snippet": "MCP helps connect LLMs to tools."
            },
            {
                "title": "Enterprise MCP",
                "url": "https://example.com/enterprise",
                "snippet": "Used for internal systems and automation."
            }
        ]
    }


# -------- Flight Search --------
class FlightSearchRequest(BaseModel):
    origin: str
    destination: str
    date: str


@router.post("/flight_search")
def flight_search(req: FlightSearchRequest):
    return {
        "origin": req.origin,
        "destination": req.destination,
        "date": req.date,
        "flights": [
            {
                "airline": "Delta",
                "price": 220,
                "departure": "08:00",
                "arrival": "09:45"
            },
            {
                "airline": "American Airlines",
                "price": 195,
                "departure": "10:15",
                "arrival": "12:00"
            }
        ]
    }


# -------- Oracle Query --------
class OracleQueryRequest(BaseModel):
    source_name: str
    query_name: str
    params: dict


@router.post("/oracle_query")
def oracle_query(req: OracleQueryRequest):
    if req.query_name == "customer_by_id":
        return {
            "source_name": req.source_name,
            "rows": [
                {
                    "customer_id": req.params.get("customer_id"),
                    "name": "John Smith",
                    "status": "Active",
                    "credit_limit": 15000
                }
            ]
        }

    return {"error": "Unknown query"}