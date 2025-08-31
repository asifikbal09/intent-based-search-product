import os
import pandas as pd
from app.services.mongo import insert_many
from app.utils.embedding import embed_text
from app.services.vector import build_index

def clean_row(row):
    return {
        "asin": str(row["asin"]),
        "title": str(row["title"]) if pd.notna(row["title"]) else "",
        "imgUrl": row.get("imgUrl"),
        "productURL": row.get("productURL"),
        "stars": float(row["stars"]) if pd.notna(row["stars"]) else None,
        "reviews": int(row["reviews"]) if pd.notna(row["reviews"]) else None,
        "price": float(row["price"]) if pd.notna(row["price"]) else None,
        "listPrice": float(row["listPrice"]) if pd.notna(row["listPrice"]) else None,
        "isBestSeller": bool(row["isBestSeller"]) if pd.notna(row["isBestSeller"]) else False,
        "boughtInLastMonth": int(row["boughtInLastMonth"]) if pd.notna(row["boughtInLastMonth"]) else None,
        "category_name": str(row["category_name"]) if pd.notna(row["category_name"]) else None,
    }

def text_for_embedding(row):
    parts = [
        str(row.get("title") or ""),
        str(row.get("category_name") or ""),
        f"rating {row.get('stars')}" if row.get("stars") else "",
        f"price {row.get('price')}" if row.get("price") else "",
    ]
    return " | ".join(p for p in parts if p)

def run(csv_path: str, limit: int | None = None):
    print(f"Loading: {csv_path}")
    df = pd.read_csv(csv_path)
    df = df.dropna(subset=["asin", "title"]).drop_duplicates(subset=["asin"])
    if limit:
        df = df.head(limit)

    docs = [clean_row(r) for _, r in df.iterrows()]
    insert_many(docs)
    print(f"Inserted {len(docs)} products into MongoDB")

    texts = [text_for_embedding(d) for d in docs]
    vectors = [embed_text(t) for t in texts]
    import numpy as np
    vectors = np.vstack(vectors)
    asins = [d["asin"] for d in docs]

    build_index(vectors, asins)
    print(f"FAISS index built with {len(asins)} vectors")

if __name__ == "__main__":
    csv = os.environ.get("CSV_PATH", "data/amazon_products.csv")
    limit_env = os.environ.get("LIMIT")
    limit_val = int(limit_env) if limit_env else None
    run(csv, limit_val)
