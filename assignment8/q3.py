from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer


texts = [
    "A local hospital introduces a digital system to schedule appointments and share patient records.",
    "Researchers develop a battery that charges electric cars faster and stores more energy.",
    "A city expands its public transport network with electric buses and real-time travel updates.",
]
interpretations = [
    "The keywords describe hospital digitization and patient record scheduling.",
    "The keywords highlight battery improvements for electric vehicles.",
    "The keywords point to public transport expansion and travel updates.",
]

count_vectorizer = CountVectorizer()
count_matrix = count_vectorizer.fit_transform(texts)

print("Bag of Words vocabulary:")
print(count_vectorizer.get_feature_names_out().tolist())
print("\nBag of Words matrix:")
print(count_matrix.toarray())

tfidf_vectorizer = TfidfVectorizer(stop_words="english")
tfidf_matrix = tfidf_vectorizer.fit_transform(texts)
terms = tfidf_vectorizer.get_feature_names_out()

print("\nTF-IDF scores:")
for index, text in enumerate(texts):
    scores = tfidf_matrix[index].toarray().ravel()
    top_indices = scores.argsort()[::-1][:3]
    top_keywords = [
        (terms[position], round(float(scores[position]), 3))
        for position in top_indices
    ]
    print(f"\nText {index + 1}: {text}")
    print(f"Top 3 keywords: {top_keywords}")
    print(f"Interpretation: {interpretations[index]}")
    print(scores.round(3))
