# 🛍️ Intent-Based Product Search

An **AI-powered product search system** that uses **Logistic Regression** for intent classification and **FAISS** for semantic vector search.  
This project allows users to **search, compare, and interact with products** via **natural language queries**.

---


---
## 🛠️ Tech Stack

- **Backend**: FastAPI, FAISS, Scikit-learn, MongoDB

- **Frontend**: React, Tailwind CSS, ShadCN/UI

- **ML**: Logistic Regression for intent classification
## ⚙️ Features

- 🔍 **Intent Classification** using Logistic Regression  
- 📊 **Product Search** with FAISS vector similarity  
- 🗄️ **MongoDB Integration** for product storage  
- 🌐 **FastAPI Backend** with CORS enabled  
- 🎨 **React + Tailwind + ShadCN UI** frontend  
- 🤝 Extensible for adding **new intents & queries**  

---

## 📂 Dataset

We use the **Amazon Products Dataset 2023 (1.4M Products)** for product search and testing.  
This dataset contains detailed product information including titles, categories, descriptions, and prices.

🔗 [Amazon Products Dataset 2023 on Kaggle](https://www.kaggle.com/datasets/asaniczka/amazon-products-dataset-2023-1-4m-products)

---

## 🚀 Installation

### 1️⃣ Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate   # On Linux/Mac
venv\Scripts\activate      # On Windows

pip install -r requirements.txt
uvicorn app:app --reload
```
### 2️⃣ Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

### 📡 API Endpoints
| Method | Endpoint  | Description                              |
| ------ | --------- | ---------------------------------------- |
| GET    | `/`       | Health check (Hello World)               |
| POST   | `/search` | Classify intent + perform product search |

#### Example Request
```json
{
  "query": "buy a new phone"
}
```
#### Example Response
```json
{
  "intent": "buy",
  "results": [
    { "product": "iPhone 15", "price": 1200 },
    { "product": "Samsung Galaxy S23", "price": 1000 }
  ]
}
```

### 📊 Training Data

The intent classifier is trained on 50+ queries covering multiple intents:

- `product_search`
- `greeting`
- `buy`
- `return`
- `search`

---
---

## 🙌 Outro  

This project demonstrates how **AI and vector search** can make product discovery smarter and more interactive.  
We’re continuously improving the system — feel free to explore, contribute, or adapt it for your own use cases. 🚀  

