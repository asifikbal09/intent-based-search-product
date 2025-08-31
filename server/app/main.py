from fastapi import FastAPI
from dotenv import load_dotenv
from app.routes import search
from app.services.vector import load_index
from fastapi.middleware.cors import CORSMiddleware

# Load environment variables
load_dotenv()

app = FastAPI(title="Intent-Based Search API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],          # List of allowed origins
    allow_credentials=True,
    allow_methods=["*"],            # Allow all HTTP methods
    allow_headers=["*"],            # Allow all headers
)

# Load FAISS index at startup
load_index()

@app.get("/")
def read_root():
    return {"message": "Welcome to the Intent-Based Search API"}

# Include search router
app.include_router(search.router)
