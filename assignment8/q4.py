import re

from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS, TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


texts = [
    (
        "Artificial intelligence systems learn patterns from data.\n"
        "Machine learning models can classify images, translate languages, and predict outcomes.\n"
        "Businesses use AI tools to automate tasks and support decisions.\n"
        "Reliable AI depends on quality data, testing, and responsible design."
    ),
    (
        "Blockchain stores records across a distributed network.\n"
        "Each block links to earlier data using cryptographic hashes.\n"
        "Businesses use blockchain to verify transactions and share records.\n"
        "Reliable blockchain systems depend on network security, consensus, and careful design."
    ),
]

stop_words = set(ENGLISH_STOP_WORDS)
tokens = [
    [
        word
        for word in re.findall(r"[a-z]+", text.lower())
        if word not in stop_words
    ]
    for text in texts
]
token_sets = [set(document_tokens) for document_tokens in tokens]
intersection = token_sets[0] & token_sets[1]
union = token_sets[0] | token_sets[1]
jaccard_similarity = len(intersection) / len(union)

vectorizer = TfidfVectorizer(stop_words="english")
tfidf_matrix = vectorizer.fit_transform([" ".join(document) for document in tokens])
cosine_score = cosine_similarity(tfidf_matrix[0], tfidf_matrix[1])[0, 0]

print("Preprocessed tokens:")
for index, document_tokens in enumerate(tokens):
    print(f"Text {index + 1}: {document_tokens}")

print(f"\nShared tokens: {sorted(intersection)}")
print(f"Jaccard similarity: {jaccard_similarity:.3f}")
print(f"TF-IDF cosine similarity: {cosine_score:.3f}")
print(
    "\nCosine similarity gives more insight here because it accounts for how "
    "important each shared term is in the two texts. Jaccard treats every "
    "distinct token equally, so it is a useful, simple measure of exact "
    "vocabulary overlap."
)
