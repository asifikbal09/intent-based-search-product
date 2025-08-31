from pymongo import MongoClient
from pymongo.collection import Collection
from dotenv import load_dotenv
import os
from typing import List, Dict

# Load .env
load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
DB_NAME = os.getenv("DB_NAME", "intent_search_db")
COLLECTION_NAME = "products"

# ---------------------------
# MongoDB Client
# ---------------------------
client = MongoClient(MONGO_URI)
db = client[DB_NAME]
collection: Collection = db[COLLECTION_NAME]

# ---------------------------
# CRUD Operations
# ---------------------------
def insert_many(docs: List[Dict]):
    """Insert multiple products into MongoDB."""
    if not docs:
        return
    # Upsert to avoid duplicates
    for doc in docs:
        collection.update_one({"asin": doc["asin"]}, {"$set": doc}, upsert=True)

def get_products_by_asins(asins: List[str]) -> List[Dict]:
    """Fetch products from MongoDB by a list of ASINs."""
    if not asins:
        return []
    cursor = collection.find({"asin": {"$in": asins}})
    products = []
    for doc in cursor:
        doc["_id"] = str(doc["_id"])  # convert ObjectId to string
        products.append(doc)
    return products

def count_products() -> int:
    """Return total number of products in collection."""
    return collection.count_documents({})
