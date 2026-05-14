from fastapi import FastAPI
from dotenv import load_dotenv

from server.routes.sources import router as sources_router
from server.routes.tools import router as tools_router
from fastapi.middleware.cors import CORSMiddleware



# Load env first
load_dotenv()

# Create app FIRST
app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for demo (later restrict)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Then include routers
app.include_router(sources_router)
app.include_router(tools_router)


@app.get("/")
def home():
    return {"message": "MCP Server Running"}
