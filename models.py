# models.py
from transformers import pipeline
import nltk
from collections import Counter

# --- NLTK Data Setup ---
try:
    nltk.data.find('corpora/stopwords')
except nltk.downloader.DownloadError:
    nltk.download('stopwords')

# --- Hugging Face Pipelines ---
sentiment_analyzer = pipeline(
    "sentiment-analysis", 
    model="distilbert/distilbert-base-uncased-finetuned-sst-2-english"
)

# --- NLP Functions ---
def analyze_sentiment(text):
    """Analyzes the sentiment of a given text string."""
    # Truncate text to the model's max input size for safety
    result = sentiment_analyzer(text[:512]) 
    return result[0]['label']