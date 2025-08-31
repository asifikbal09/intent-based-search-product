import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

# Example labeled dataset (you should expand this!)
training_data = [
    # ----------------
    # PRODUCT_SEARCH
    # ----------------
    ("buy a new phone", "product_search"),
    ("order shoes online", "product_search"),
    ("where can I purchase a laptop", "product_search"),
    ("best camera reviews", "product_search"),
    ("compare iphone vs samsung", "product_search"),
    ("find budget-friendly headphones", "product_search"),
    ("recommend me a smartwatch under 200", "product_search"),
    ("is there a discount on gaming laptops", "product_search"),
    ("cheapest iPhone available now", "product_search"),
    ("top-rated washing machines", "product_search"),
    ("search for wireless earbuds", "product_search"),
    ("which DSLR is best for beginners", "product_search"),
    ("suggest a book for software engineering", "product_search"),
    ("new arrivals in men's jackets", "product_search"),
    ("where can I find kitchen appliances", "product_search"),
    ("show me trending fashion shoes", "product_search"),
    ("product details of Sony TV 55 inch", "product_search"),
    ("compare MacBook Air and Dell XPS", "product_search"),
    ("find skincare products for oily skin", "product_search"),
    ("is PlayStation 5 available now", "product_search"),

    # ----------------
    # GREETING
    # ----------------
    ("hello", "greeting"),
    ("hi", "greeting"),
    ("hey there", "greeting"),
    ("good morning", "greeting"),
    ("good evening", "greeting"),
    ("how are you", "greeting"),
    ("what's up", "greeting"),
    ("long time no see", "greeting"),
    ("yo", "greeting"),
    ("hey buddy", "greeting"),
    ("hi there, how's it going", "greeting"),
    ("good to see you", "greeting"),
    ("hello assistant", "greeting"),
    ("hey, how’s your day", "greeting"),
    ("hi friend", "greeting"),

    # ----------------
    # OTHER (general / small talk / random queries)
    # ----------------
    ("tell me a joke", "other"),
    ("what's the weather today", "other"),
    ("who is the CEO of Tesla", "other"),
    ("set a reminder for tomorrow", "other"),
    ("how to cook pasta", "other"),
    ("translate hello to Spanish", "other"),
    ("play some music", "other"),
    ("open my calendar", "other"),
    ("what time is it now", "other"),
    ("share some motivational quotes", "other"),
    ("news headlines today", "other"),
    ("remind me to call mom", "other"),
    ("tell me about machine learning", "other"),
    ("how many countries are in Europe", "other"),
    ("who won the last world cup", "other"),
    ("where is the Eiffel Tower located", "other"),
    ("give me directions to the airport", "other"),
    ("set an alarm for 7 am", "other"),
    ("how old is Elon Musk", "other"),
    ("explain blockchain in simple words", "other"),
]

X_train = [text for text, label in training_data]
y_train = [label for text, label in training_data]

# Vectorizer + model
vectorizer = TfidfVectorizer()
X_vec = vectorizer.fit_transform(X_train)

model = LogisticRegression(max_iter=200)
model.fit(X_vec, y_train)

# Save model + vectorizer
with open("storage/intent_model.pkl", "wb") as f:
    pickle.dump(model, f)

with open("storage/intent_vectorizer.pkl", "wb") as f:
    pickle.dump(vectorizer, f)

print("✅ Intent classifier trained and saved in storage/")
