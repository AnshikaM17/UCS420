from pathlib import Path

from textblob import TextBlob
from wordcloud import WordCloud


reviews = [
    "The headphones have clear sound, comfortable ear cups, and impressive battery life.",
    "Setup was simple and the speaker fills my room with rich, balanced audio.",
    "This product is awful, unreliable, and completely disappointing.",
    "The package arrived on Tuesday and contains a cable, a manual, and two adapters.",
]

positive_reviews = []

for index, review in enumerate(reviews, start=1):
    sentiment = TextBlob(review).sentiment
    if sentiment.polarity > 0:
        label = "Positive"
        positive_reviews.append(review)
    elif sentiment.polarity < 0:
        label = "Negative"
    else:
        label = "Neutral"

    print(f"Review {index}: {review}")
    print(f"Polarity: {sentiment.polarity:.3f}")
    print(f"Subjectivity: {sentiment.subjectivity:.3f}")
    print(f"Classification: {label}\n")

positive_text = " ".join(positive_reviews)
word_cloud = WordCloud(
    width=1000,
    height=600,
    background_color="white",
).generate(positive_text)

output_path = Path(__file__).with_name("positive_reviews_wordcloud.png")
word_cloud.to_file(str(output_path))
print(f"Positive-review word cloud saved to: {output_path}")
