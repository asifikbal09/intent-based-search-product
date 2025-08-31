from fastapi import APIRouter
from pydantic import BaseModel
from typing import List

from app.utils.embedding import embed_text
from app.services.vector import search_top_k
from app.services.mongo import get_products_by_asins
from app.models.intent_classifier import predict_intent  # <-- Now works

router = APIRouter(prefix="/search", tags=["search"])

# ---------------------------
# Pydantic Models
# ---------------------------
class SearchRequest(BaseModel):
    query: str
    top_k: int = 10

class Product(BaseModel):
    asin: str
    title: str
    imgUrl: str | None = None
    productURL: str | None = None
    stars: float | None = None
    reviews: int | None = None
    price: float | None = None
    listPrice: float | None = None
    isBestSeller: bool | None = False
    boughtInLastMonth: int | None = None
    category_name: str | None = None

class SearchResponse(BaseModel):
    intent: str
    results: List[Product] | None = None
    message: str | None = None

# ---------------------------
# Routes
# ---------------------------

@router.post("/", response_model=SearchResponse)
def search_products(req: SearchRequest):
    # 1️⃣ Detect intent
    intent = predict_intent(req.query)

    if intent == "product_search":
        # 2️⃣ Normal product search
        query_vec = embed_text(req.query)
        top_asins = search_top_k(query_vec, k=req.top_k)
        products = get_products_by_asins(top_asins)
        return {"intent": intent, "results": products}

    elif intent == "greeting":
        return {"intent": intent, "message": "Hello 👋! How can I help you today?"}

    elif intent == "return":
        return {"intent": intent, "message": "You can return a product within 30 days. Please provide your order ID."}

    else:
        return {"intent": "other", "message": "Sorry, I didn't understand that. Can you rephrase?"}
