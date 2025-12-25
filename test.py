# test_model.py
from transformers import pipeline

print("Attempting to load the sentiment analysis model...")
print("NOTE: The first time this runs, it needs to download the model (approx. 250 MB).")
print("This can take a few minutes on a slow connection. Please be patient.")

try:
    # This is the line that initializes and may download the model
    sentiment_analyzer = pipeline(
        "sentiment-analysis",
        model="distilbert/distilbert-base-uncased-finetuned-sst-2-english"
    )
    print("\n✅ SUCCESS! The model was loaded correctly.")

except Exception as e:
    print(f"\n❌ FAILED: An error occurred while trying to load the model.")
    print(f"Error details: {e}")