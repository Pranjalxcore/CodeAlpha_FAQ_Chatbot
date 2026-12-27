# CodeAlpha FAQ Chatbot
A chatbot that answers questions about the CodeAlpha AI internship (Task 2).

## How it works
1. NLTK tokenizes and stems the text, and common words are removed.
2. TF-IDF turns each FAQ question into a vector.
3. Cosine similarity picks the closest question. Below 25% the bot says it does not know.

## Run
    pip install -r requirements.txt
    streamlit run app.py

## Files
- `app.py`: chat interface
- `chatbot.py`: matching logic
- `faqs.json`: questions and answers (edit to add more)

## Limitations
It matches words, not meaning, so very different phrasing or spelling mistakes may not match.
