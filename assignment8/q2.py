import re

import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer


nltk.download("stopwords", quiet=True)
nltk.download("wordnet", quiet=True)

text = (
    "Technology is my favorite topic because it turns creative ideas into useful "
    "tools. It connects people across distances and helps us solve complex problems. "
    "I enjoy learning how artificial intelligence, computers, and mobile devices "
    "shape everyday life. Technology also encourages innovation in education, "
    "healthcare, and communication. The best inventions make life simpler while "
    "opening new possibilities for the future."
)

words = re.findall(r"[A-Za-z]+", text.lower())
stop_words = set(stopwords.words("english"))
filtered_words = [word for word in words if word not in stop_words]

stemmer = PorterStemmer()
lemmatizer = WordNetLemmatizer()

stemmed_words = [stemmer.stem(word) for word in filtered_words]
lemmatized_words = [lemmatizer.lemmatize(word) for word in filtered_words]

print("Words containing only alphabets:")
print(words)
print("\nWords after stopword removal:")
print(filtered_words)
print("\nStemmed words using PorterStemmer:")
print(stemmed_words)
print("\nLemmatized words using WordNetLemmatizer:")
print(lemmatized_words)
print(
    "\nComparison:\n"
    "Stemming removes or changes word endings without checking whether the result "
    "is a valid word, so it is useful when speed and grouping related word forms "
    "matter. Lemmatization uses vocabulary and linguistic rules to return a "
    "dictionary form, so it is preferable when readable, meaningful words are "
    "important."
)
