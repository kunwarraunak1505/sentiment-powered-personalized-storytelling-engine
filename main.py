import nltk
from transformers import pipeline
import numpy as np

# Download necessary NLTK data (only needs to be done once)
try:
    nltk.data.find('tokenizers/punkt')
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('punkt')
    nltk.download('stopwords')


# Synthetic emotional data and story elements
emotional_data = {
    "user_id": [1, 1, 1, 2, 2, 2],
    "timestamp": ["2024-10-27 10:00", "2024-10-27 10:05", "2024-10-27 10:10", "2024-10-27 10:15", "2024-10-27 10:20", "2024-10-27 10:25"],
    "sentiment": ["positive", "negative", "neutral", "positive", "positive", "negative"]
}

story_elements = {
    "positive": ["sunshine", "laughter", "friends", "adventure"],
    "negative": ["darkness", "tears", "loneliness", "danger"],
    "neutral": ["house", "walk", "day", "night"]
}

# Sentiment analysis pipeline (using a pre-trained model for simplicity)
classifier = pipeline("sentiment-analysis")

def generate_story(user_id, sentiment_history):
    """Generates a short story based on user's sentiment history."""

    # Simple story generation logic (can be significantly improved)
    story = "Once upon a time, there was a person named Alex. "
    for sentiment in sentiment_history:
        if sentiment == "positive":
            story += f"They experienced {np.random.choice(story_elements['positive'])}. "
        elif sentiment == "negative":
            story += f"They faced {np.random.choice(story_elements['negative'])}. "
        else:
            story += f"They went for a {np.random.choice(story_elements['neutral'])}. "
    story += "The end."
    return story


# Example usage:
for user_id in np.unique(np.array(emotional_data['user_id'])):
    user_data = [item for i,item in enumerate(emotional_data['sentiment']) if emotional_data['user_id'][i] == user_id]
    generated_story = generate_story(user_id, user_data)
    print(f"Story for user {user_id}:\n{generated_story}\n")

#Note:  This is a simplified example. A robust system would require more sophisticated NLP techniques, 
#       a larger dataset, and more advanced story generation algorithms.  Error handling and more 
#       refined sentiment analysis are also crucial for a production-ready system.